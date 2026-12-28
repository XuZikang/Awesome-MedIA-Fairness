"""Prepare verified publication upgrades. Apply only explicitly selected pairs."""
import argparse
from datetime import date
import json
from pathlib import Path
import re

from scripts.publication_tracking import doi, normal
from scripts.publish_catalog import same_record
from scripts.venue_policy import assess_venue, load_policy
from scripts.render_catalog import validate_records, main as render_catalog


def candidates(papers, catalog):
    policy = load_policy()
    for p in papers:
        if p.get('publication_tracking', {}).get('status') != 'checked':
            continue
        formal = p.get('formal_publications', [])
        if len(formal) != 1 or p.get('formal_publication_candidates'):
            continue
        f = formal[0]
        if f.get('confidence') not in {
                'explicit_arxiv_doi_and_corroborated_metadata',
                'explicit_preprint_doi_and_corroborated_metadata', 'registered_is_preprint_of',
                'registered_has_preprint'}:
            continue
        identifier = doi(f['doi'])
        if (not re.fullmatch(r'10\.\d{4,9}/[^\s<>]+', identifier)
                or not f.get('title') or not f.get('published')
                or assess_venue(f, policy)['status'] != 'eligible'):
            continue
        matches = [r for r in catalog if same_record(p, r)]
        if len(matches) != 1:
            continue
        r = matches[0]
        paper_url = r['links']['Paper']
        if not (r.get('publication_kind') == 'preprint' or
                re.match(r'https://(?:www\.)?(?:arxiv|medrxiv|biorxiv)\.org/', paper_url)):
            continue
        if 'Preprint' in r['links'] or any(doi(x.get('doi', '')) == identifier and x is not r
                                           for x in catalog):
            continue
        if any(x is not r and normal(x['title']) == normal(f['title']) for x in catalog):
            continue
        if not ((p.get('arxiv_id') and p['arxiv_id'] == r.get('arxiv_id'))
                or (p.get('doi') and doi(p['doi']) == doi(r.get('doi','')))
                or paper_url == p.get('url')):
            continue
        yield p['id'], r, f


def prepare(root, selection=None):
    data = root/'data'
    records = json.loads((data/'catalog.json').read_text())
    papers = json.loads((data/'literature-state.json').read_text())['papers']
    lines = ['# 正式版本升级候选', '', '人工核对题名、版本、方法与摘要后，按编号和正式 DOI 单独确认。', '']
    selected = False
    for pid, r, f in list(candidates(papers, records)):
        if selection != (pid, doi(f['doi'])):
            lines += [f"- `{pid}` [{r['title']}]({r['links']['Paper']}) → [{f['title']}](https://doi.org/{f['doi']})", '']
            continue
        if selected:
            raise ValueError('Ambiguous upgrade')
        selected = True
        r['preprint_record'] = {k:r.pop(k) for k in ('doi','arxiv_id','title','source','publication_date',
                                 'publication_kind','venue','journal_title','journal_issns','conference') if k in r}
        r['links']['Preprint'] = r['links']['Paper']
        r['links']['Paper'] = 'https://doi.org/'+doi(f['doi'])
        r.update({k:f[k] for k in ('doi','title','journal_title','journal_issns','conference','publication_kind') if k in f})
        r.update(year=f['published'][:4], publication_date=f['published'], source='crossref',
                 venue=f.get('journal_title') or f.get('conference'), formal_publications=[f],
                 venue_assessment=assess_venue(f), promotion=dict(id=pid, date=date.today().isoformat()))
    if selection:
        if not selected:
            raise ValueError('No unique verified, eligible publication matches the selected pair')
        validate_records(records)
        (data/'catalog.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
        render_catalog(root)
    (root/'reports/promotion-review.md').write_text('\n'.join(lines).rstrip()+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--approved-pair', nargs=2, metavar=('PAPER_ID','DOI'))
    args = parser.parse_args()
    prepare(args.root, tuple(args.approved_pair) if args.approved_pair else None)
