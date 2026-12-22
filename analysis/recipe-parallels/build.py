"""Build the offline formula viewer using Python 3 and the vips CLI."""
import csv
import json
import re
from hashlib import sha256
from os.path import relpath
from pathlib import Path
from subprocess import run
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
ASSETS = ROOT / 'assets'
ATLAS = ROOT.parent / 'reproductive-tests' / '05-recipes' / 'rows.csv'
JARS = ROOT.parent / 'vessel-comparison' / 'canisters.tsv'
VIEWS = ROOT.parent / 'canister-parallels' / 'assets'


def read(path, header=None):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t')
        if header and rows.fieldnames != header.split():
            raise ValueError(f'Check columns in {path}')
        for i, row in enumerate(rows, 2):
            if None in row or None in row.values():
                raise ValueError(f'Check fields in {path} line {i}')
            yield row


def local(path):
    path = path.resolve(strict=True)
    if not path.is_file() or PROJECT not in path.parents:
        raise ValueError(f'Expected a file within the project at {path}')
    return quote(relpath(path, ROOT))


def make_view(path, src, op, *args):
    if not path.exists() or path.stat().st_mtime < max(f.stat().st_mtime for f in (ATLAS, src)):
        run(['vips', op, src, f'{path}[Q=93]', *map(str, args)], check=True)
    return local(path)


def drawings():
    index = {r['file']: r for r in read(PROJECT / 'index.csv')}
    plants = {}
    for r in read(ATLAS):
        n = r['drawing']
        page = index[r['scan']]
        box = [int(r[k]) for k in ('x0', 'y0', 'x1', 'y1')]
        x, y, right, bottom = box
        if n in plants or not (0 <= x < right <= int(page['width']) and 0 <= y < bottom <= int(page['height'])):
            raise ValueError(f'Check box for drawing {n}')
        src = PROJECT / page['file']
        plants[n] = dict(box=box, scan=page['order'], folio=r['folio'], yale=page['yale_original_url'],
                         tiff=local(src), image=make_view(ASSETS / f'p{n}.webp', src, 'crop',
                                                        x, y, right-x, bottom-y))
    return plants


def vessels():
    index = {r['order']: r for r in read(PROJECT / 'index.csv')}
    result = {}
    for r in read(JARS):
        jar, scan = r['canister'], r['scan']
        src = (JARS.parent / r['local_file']).resolve()
        page = index[scan]
        if src != PROJECT / page['file'] or page['yale_original_url'] != r['yale']:
            raise ValueError(f'Check reference for J{jar}')
        box = [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]
        x, y, right, bottom = box
        image = VIEWS / f'canister-{jar}.webp'
        preview = VIEWS / f'scan-{scan}.webp'
        # Reuse the earlier gallery's lossless details and browsable page views if present.
        result[jar] = dict(box=box, scan=scan, folio=r['panel'], yale=r['yale'], tiff=local(src),
                           width=int(page['width']), height=int(page['height']),
                           page=local(preview) if preview.is_file() else make_view(
                               ASSETS / preview.name, src, 'thumbnail', 2400),
                           image=local(image) if image.is_file() else make_view(
                               ASSETS / image.name, src, 'crop', x, y, right-x, bottom-y))
    if list(map(int, result)) != list(range(1, 46)):
        raise ValueError('Check vessel numbering')
    return result


def sources(kind):
    recipes = kind == 'recipes'
    header = ('id work date location purpose names english botanical n_all n_botanical notes url local'
              if recipes else 'work date shelfmark folio what_shown what_text_says limits url figure original')
    result = {}
    for path in sorted(ROOT.glob(f'*/{kind}.tsv')):
        folder = path.parent
        for i, row in enumerate(read(path, header), 1):
            key = row.get('id', f'{folder.name}-{i}')
            if not key or key in result or urlsplit(row['url']).scheme not in {'https', 'http'}:
                raise ValueError(f'Check ID and URL in {path} line {i+1}')
            if recipes:
                for column, count in [('english', 'n_all'), ('botanical', 'n_botanical')]:
                    row[column] = row[column].split(' + ') if row[column] else []
                    row[count] = int(row[count])
                    if len(row[column]) != row[count]:
                        raise ValueError(f'Check {column} count for {key} in {path}')
            for field in (['local'] if recipes else ['figure', 'original']):
                value, sep, frag = row[field].partition('#')
                row[field] = local(folder / value)
                if not sep and value.lower().endswith('.pdf') and urlsplit(row['url']).fragment.startswith('page='):
                    sep, frag = '#', urlsplit(row['url']).fragment
                row[field] += sep + frag
            if recipes and folder.name == 'english' and row['local'].endswith('ingredients.pdf'):
                start = re.search(r'via Data Set S1, p\. (\d+) row', row['location'])
                if start:
                    fragment = '#page=' + start.group(1)
                    row['local'] += fragment
                    if row['url'].endswith('.pdf'):
                        row['url'] += fragment
            row['id'] = key
            row['source'] = folder.name
            row['links'] = {label: local(folder / f) for label, f in
                            [('Notes', 'README.md'), ('Sources', 'sources.tsv')] if (folder / f).is_file()}
            result[key] = row
    return result


def hypotheses(plants):
    for line, r in enumerate(read(PROJECT / 'Historical plant matches.csv'), 2):
        n = r['Position'].lstrip('#')
        rank = r['Rank in historical reading']
        if n in plants and r['Folio'] == plants[n]['folio'] and rank in ('1', '2'):
            plants[n].setdefault('names', {})[rank] = dict(
                label=r['Plant'], taxon=r['Taxon'], why=r['Candidate traits and limitations'], line=line)
            plants[n]['features'] = r['Features']


def groups(plants, jars):
    folder = ROOT / 'formulas'
    for jar in jars.values():
        jar['groups'] = {'main': []}
    for file in ('slots.tsv', 'variants.tsv'):
        for r in read(folder / file):
            n = r['drawing']
            jar = jars[r['canister']]
            if file == 'slots.tsv':
                jar.update(note='', status=r['status'])
            if not n:
                continue
            p = plants[n]
            if p['box'] != [int(r[k]) for k in ('left','top','right','bottom')] or p['scan'] != r['scan']:
                raise ValueError(f'Check # {n} in {file}')
            jar['groups'].setdefault(r.get('variant', 'main'), []).append(n)
            p.update(parts=r['recorded_parts'], confidence=r['part_confidence'], band=r['band'])
    if (folder / 'formulas.tsv').is_file():
        for r in read(folder / 'formulas.tsv'):
            jars[r['canister']].update(note=r['note'], status=r['status'])


def results(recipes, jars):
    path = ROOT / 'test' / 'comparisons.tsv'
    tests = {}
    if not path.exists():
        print('No comparisons yet')
        return tests
    for r in read(path.with_name('inputs.tsv')):
        if sha256((PROJECT / r['project_path']).read_bytes()).hexdigest() != r['sha256']:
            raise ValueError(f"Stale comparisons for {r['project_path']}. Run test/compare.py first.")
    for r in read(path):
        jar, variant, mode, recipe = (r[k] for k in ('canister','variant','mode','recipe'))
        group = jars[jar]['groups'][variant]
        if len(group) != int(r['n_slots']) or any(
                recipes[recipe][k] != int(r[k]) for k in ('n_all', 'n_botanical')):
            raise ValueError(f'Stale comparison for J{jar} and {recipe}')
        record = dict(matched=int(r['matched']), complete=r['complete'])
        if record['matched']:
            record.update({k: json.loads(r[k]) for k in ('assigned','missing','unused')})
            record.update({k: int(r[k]) for k in ('botanical_match','full_match')})
        tests.setdefault(f'{jar}/{variant}/{mode}', {})[recipe] = record
    for key, comparisons in tests.items():
        if comparisons.keys() != recipes.keys():
            raise ValueError(f'Stale comparison coverage for {key}. Run test/compare.py first.')
    return tests


def build():
    jars, plants = vessels(), drawings()
    hypotheses(plants)
    groups(plants, jars)
    recipes, folios = sources('recipes'), sources('folios')
    tests = results(recipes, jars)
    root_path = ROOT / 'root-test' / 'comparisons.tsv'
    if root_path.is_file():
        for r in read(root_path):
            if r['layout'] == 'default' and r['model'] == 'all_clear':
                jars[r['canister']].setdefault('roots', {})[r['id']] = r
    notes = {'Group boundaries': 'formulas/README.md', 'Name test': 'test/README.md',
             'Root counts': 'root-test/README.md', 'Paired lists': 'pairs/README.md',
             'Term mapping': 'test/terms.tsv', 'Findings': 'README.md',
             'Drawing register': 'formulas/slots.tsv', 'Historical names': '../../Historical plant matches.csv'}
    links = {k: local(ROOT / path) for k, path in notes.items() if (ROOT / path).is_file()}
    data = dict(jars=jars, plants=plants, recipes=recipes, folios=folios, tests=tests, links=links)
    (ASSETS / 'data.js').write_text('const data = ' + json.dumps(
        data, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print(f'{len(jars)} jars, {len(plants)} drawings, {len(recipes)} recipes, {len(folios)} folios, '
          f'{sum(map(len,tests.values()))} comparisons')
    for key, f in folios.items():
        print(f"#folios/{key}  {f['shelfmark']} {f['folio']}")


if __name__ == '__main__':
    build()
