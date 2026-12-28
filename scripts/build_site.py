"""Build a standalone Pages artifact from the approved public catalog only."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('title', 'year', 'venue', 'publication_date', 'method', 'kind', 'publication_type', 'authors', 'tldr_en')


def project(records):
    result = []
    for paper in records:
        item = {key: paper[key] for key in FIELDS if key in paper}
        item['metadata'] = {key: paper['metadata'][key] for key in ('Domain', 'Focus', 'Stage', 'Attributes')}
        item['links'] = {key: value for key, value in paper['links'].items()
                         if key in ('Paper', 'Preprint', 'Code') and isinstance(value, str) and value.startswith('https://')}
        result.append(item)
    return result


def build(output):
    output = Path(output)
    # Never copy the repository, screening queues, or private runtime state.
    output.mkdir(parents=True, exist_ok=True)
    for name in ('index.html', 'styles.css', 'app.js', 'catalog.mjs'):
        shutil.copyfile(ROOT / 'site' / name, output / name)
    records = json.loads((ROOT / 'data/catalog.json').read_text())
    (output / 'catalog.json').write_text(json.dumps(project(records), ensure_ascii=False))
    (output / '.nojekyll').touch()
    print(f'Built {len(records)} approved catalog entries in {output}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='_site')
    build(parser.parse_args().output)
