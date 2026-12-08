import json
import tempfile
import unittest
from pathlib import Path
from scripts.build_site import build, project, ROOT


class SiteTest(unittest.TestCase):
    def test_projection_omits_workflow_evidence(self):
        records = json.loads((ROOT / 'data/catalog.json').read_text())
        public = project(records)
        self.assertEqual(len(public), len(records))
        self.assertEqual([p['title'] for p in public], [p['title'] for p in records])
        for paper in public:
            self.assertEqual(set(paper['metadata']), {'Domain', 'Focus', 'Stage', 'Attributes'})
            self.assertNotIn('human_review', paper)
            self.assertNotIn('sources', paper)
            self.assertNotIn('venue_assessment', paper)
            self.assertEqual(len(paper['tldr_en']), 3)
            self.assertTrue(paper['links']['Paper'].startswith('https://'))

    def test_build_only_publishes_site_files(self):
        with tempfile.TemporaryDirectory() as folder:
            build(folder)
            self.assertEqual({p.name for p in Path(folder).iterdir()},
                             {'index.html', 'styles.css', 'app.js', 'catalog.mjs', 'catalog.json', '.nojekyll'})
            self.assertNotIn('reports/', (Path(folder) / 'catalog.json').read_text())
