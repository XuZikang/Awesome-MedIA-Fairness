import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import approved_queue
from scripts.literature_pipeline import discovery, sources, open_access
from scripts.literature_pipeline.analysis import fetch_evidence, _full_text_routes
from scripts.literature_pipeline.official_lists import _list_entries
from scripts.literature_pipeline.cli import connect, ingest
from scripts.publication_tracking import prioritize
from scripts.screening_policy import content_version
from tests.test_discovery import medrxiv_payload


class IncrementalTests(unittest.TestCase):
    def pages(self, first, second, server='medrxiv'):
        with patch.object(discovery, '_request', side_effect=[first, second]):
            return discovery.fetch_medrxiv('2026-11-01', '2026-11-30', dict(server=server))

    def page(self, n, total):
        return medrxiv_payload([{'title': str(n), 'date': '2026-11-01', 'version': '1',
                                 'doi': '10.1101/2026.11.01.' + str(n)}], total)

    def test_partial_pages_preserved(self):
        for second in (self.page(2, 3), self.page(1, 2), medrxiv_payload([], 2),
                       OSError('down'), b'not JSON'):
            with self.subTest(second=second):
                rows, complete, total = self.pages(self.page(1, 2), second)
                self.assertEqual((len(rows), complete, total), (1, False, 2))

    def test_biorxiv_full_text_identity(self):
        rows, complete, total = self.pages(self.page(1, 2), self.page(2, 2), 'biorxiv')
        self.assertEqual((len(rows), complete, total), (2, True, 2))
        self.assertIn('www.biorxiv.org', rows[0]['url'])
        self.assertIn('www.biorxiv.org', next(_full_text_routes(rows[0]))[1])

    def test_revision_feed_and_limit(self):
        rows = [dict(arxiv_id=str(i), updated='2026-12-'+d, published='2024-01-01')
                for i, d in enumerate(['28', '22', '11'])]
        with patch.object(sources, '_request') as req, patch.object(
                sources, '_parse_arxiv', return_value=(rows, 42)):
            result = sources.fetch_arxiv_updates('ti:bias', '2026-12-12', '2026-12-26')
            self.assertIn('sortBy=lastUpdatedDate', req.call_args.args[0])
            self.assertNotIn('submittedDate', req.call_args.args[0])
            self.assertTrue(result['complete'])
            self.assertEqual(result['records'], [rows[1]])
        with patch.object(sources, '_request'), patch.object(sources, '_parse_arxiv', return_value=(rows[:1], 2)):
            self.assertFalse(sources.fetch_arxiv_updates('x', '2026-12-12', '2026-12-26', 1)['complete'])

    def test_renamed_preprint_keeps_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = connect(Path(tmp)/'a.db')
            try:
                p = dict(title='Old', source='arxiv', version='1', arxiv_id='2612.00001',
                         url='https://arxiv.org/abs/2612.00001')
                pid, _ = ingest(db, p, '2026-12-01')
                other, _ = ingest(db, dict(p, title='New', version='2'), '2026-12-02')
                self.assertEqual(pid, other)
                self.assertEqual(json.loads(db.execute('SELECT payload FROM papers').fetchone()[0])['title'], 'New')
            finally:
                db.close()

    def test_acl_new_markup_and_pmlr(self):
        html = ('<strong><a class=align-middle href=/2026.acl-long.1/>Fairness</a></strong>'
                '<div class="card-body p-3 small acl-markup-paragraphs"><p>Clinical AI</p></div>')
        self.assertEqual(next(_list_entries(html, 'acl_anthology', '2026'))['abstract'], 'Clinical AI')
        html = '<p class="title">Fairness</p><a href="https://proceedings.mlr.press/v315/test.html">abs</a>'
        self.assertEqual(next(_list_entries(html, 'pmlr', '2026'))['path'], '/v315/test.html')

    def test_approved_first_and_oldest_reserved(self):
        due = [dict(id=str(i), title=str(i)) for i in range(10)]
        ledger = {'9': dict(decision='approve', content_version=content_version(due[9]))}
        chosen = prioritize(due, 5, ledger, [], {'1', '2', '3', '4'})
        self.assertEqual([p['id'] for p in chosen], ['9','1','2','3','0'])

    def test_oa_identity_and_redirect_policy(self):
        for url in ('http://arxiv.org/a', 'https://arxiv.org.evil.test/a', 'https://localhost/a',
                    'https://raw.githubusercontent.com/other/a.pdf', 'https://www.nature.com/a?token=secret'):
            self.assertFalse(open_access.allowed_pdf(url))
        row = {'doi':'https://doi.org/10.1234/other','locations':[dict(is_oa=True,pdf_url='https://arxiv.org/a')]}
        with patch.object(open_access, 'lookup', return_value=row):
            self.assertEqual(list(open_access.locations(dict(doi='10.1234/test'), 1, [])), [])

    def test_local_pdf_must_match(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict('os.environ', {'LITERATURE_PDF_DIR':tmp}):
            Path(tmp,'p-123.pdf').write_bytes(b'%PDF-fixture')
            p = dict(id='p-123',title='Original clinical paper',url='https://example.org')
            with patch.object(open_access.subprocess,'run') as run:
                run.return_value.stdout = b'Other paper '*300
                self.assertEqual(fetch_evidence(p,extended=True)['level'], 'abstract')
                run.return_value.stdout = b'Original clinical paper '+b'experiment '*300
                self.assertEqual(fetch_evidence(p,extended=True)['origin'], 'local_pdf')

    def test_approved_queue_is_idempotent_and_version_bound(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = root/'data'
            data.mkdir()
            p = dict(title='Example',id='p-123',source='arxiv',arxiv_id='2612.00001')
            ledger = {p['id']:dict(decision='approve',content_version=content_version(p),fingerprint='abc')}
            (data/'curation-decisions.json').write_text(json.dumps(ledger))
            (data/'catalog.json').write_text('[]')
            state = dict(papers=[p],analyses=[[p['id'],'abc',{}]])
            file = data/'literature-state.json'
            file.write_text(json.dumps(state))
            with patch.object(approved_queue,'probe',return_value=('ready',[])) as probe:
                for _ in range(2):
                    queue = approved_queue.refresh(root,'2026-12-26',1)
                    self.assertEqual(queue['p-123']['status'], 'ready')
                probe.assert_called_once()
                state['analyses'][0][1]='different'
                file.write_text(json.dumps(state))
                self.assertEqual(approved_queue.refresh(root,'2027-01-03',1)['p-123']['status'],'changed')
                p['title']='New version'
                file.write_text(json.dumps(state))
                self.assertFalse(approved_queue.refresh(root,'2027-01-03',1))
                self.assertEqual((data/'catalog.json').read_text(),'[]')

    def test_replaying_packet_updates_counts_and_one_result(self):
        from scripts.publish_catalog import apply_review
        from scripts.literature_pipeline.analysis import review_fingerprint
        from tests.test_literature_pipeline import record, analysis
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            data=root/'data'
            data.mkdir()
            reports=root/'reports'
            reports.mkdir()
            (reports/'run-status.json').write_text('{"date":"2026-12-26"}')
            (data/'catalog.json').write_text('[]')
            paper=dict(record(),id='p-abc',first_seen='2026-12-01')
            fp=review_fingerprint(paper)
            state=dict(format_version=1,papers=[paper],aliases=[],checkpoints={},
                       analyses=[['p-abc',fp,analysis()]])
            (data/'literature-state.json').write_text(json.dumps(state))
            packet=root/'human.md'
            packet.write_text('## p-abc\n\n审核决定：通过\n证据版本：'+fp+'\n')
            with patch('scripts.publish_catalog.fetch_evidence',return_value=dict(level='abstract')):
                for _ in range(2):
                    self.assertEqual(apply_review(root,packet),dict(added=0,failures=1))
            self.assertEqual((reports/'catalog-screening.md').read_text().count('## '+paper['title']),1)
            self.assertEqual(json.loads((reports/'run-status.json').read_text())['human_review'],
                             dict(catalog_total=0,pending=0,approved_waiting=1,automatic_inclusion=False))

    def test_promote_only_verified_pair_preserves_preprint(self):
        from scripts.promotions import prepare
        from scripts.publish_catalog import same_record
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            data=root/'data'
            data.mkdir()
            (root/'reports').mkdir()
            paper=json.loads((Path(__file__).resolve().parents[1]/'data/catalog.json').read_text())[-1]
            paper.update(publication_kind='preprint',arxiv_id='2612.12345',title='Clinical fairness study')
            paper['links']['Paper']='https://arxiv.org/abs/2612.12345'
            dest=data/'catalog.json'
            dest.write_text(json.dumps([paper]))
            formal=dict(title='Clinical fairness final study',doi='10.1234/paper',
                        publication_kind='journal-article',published='2026-11-11',
                        journal_title='Medical Image Analysis',confidence='registered_is_preprint_of')
            state=dict(papers=[dict(id='p-abc',title=paper['title'],arxiv_id=paper['arxiv_id'],
                                    publication_tracking=dict(status='checked'),formal_publications=[formal])])
            (data/'literature-state.json').write_text(json.dumps(state))
            prepare(root)
            self.assertEqual(json.loads(dest.read_text()),[paper])
            with self.assertRaises(ValueError):
                prepare(root,('p-abc','10.1234/wrong'))
            with patch('scripts.promotions.render_catalog'):
                prepare(root,('p-abc','10.1234/paper'))
            upgraded,=json.loads(dest.read_text())
            self.assertEqual(upgraded['links']['Preprint'],paper['links']['Paper'])
            self.assertTrue(same_record(paper,upgraded))
            self.assertEqual(upgraded['doi'],formal['doi'])
