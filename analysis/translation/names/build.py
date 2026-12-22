"""Rebuild the curated historical name comparisons from offline registers only."""
import argparse
import csv
import hashlib
import io
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HERBS = ROOT / 'analysis/herbal-index'
SHELF = ROOT / 'analysis/manuscript-shelf'
STUDY = ROOT / 'analysis/shelf-study'
VENICE = ROOT / 'analysis/north-italy/herbals'
RELATIONS = {'name', 'variety', 'broader', 'ambiguous', 'competitor', 'contrast', 'product', 'unlabelled'}


def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        for i, row in enumerate(csv.DictReader(f, delimiter='\t'), 2):
            row['_line'] = f'{path.relative_to(ROOT)}#L{i}'
            yield row


def keyed(path, *keys):
    result = {}
    for r in rows(path):
        k = r[keys[0]] if len(keys) == 1 else tuple(r[x] for x in keys)
        assert k not in result, (path, k)
        result[k] = r
    return result


@lru_cache(None)
def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def verify(path, expected):
    path = ROOT / path.split('#')[0]
    assert path.is_file() and sha256(path) == expected, path


def write(filename, data, check):
    target = HERE / filename
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, list(data[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(data)
    if check:
        assert target.read_bytes() == out.getvalue().encode(), f'Out of date {target}'
    else:
        target.write_bytes(out.getvalue().encode())
    print(filename, len(data))


def choose(file):
    seen = set()
    for line in (HERE / file).read_text().splitlines():
        terms, *forms, note = line.split(' | ')
        n, relation, *keys = terms.split()
        assert relation in RELATIONS and keys and note and len(forms) == int(file.startswith('shelf-')), line
        for key in keys:
            assert (n, key) not in seen, (n, key)
            seen.add((n, key))
            yield int(n), key, relation, note, ''.join(forms)


def mode(r):
    source = Path(r['input']).stem
    modes = {
        'purdue': 'Purdue Greek name in transliteration',
        'm873': 'Morgan catalogue transcription',
        'cotton': 'Cockayne edition or translation',
        'wagner': 'Wagner figure name, sometimes from an edition',
        'carrara': 'British Library catalogue quotation',
        'marciana': 'Venice rubric or name list, normalized',
        'well336': 'Italian caption or opening, normalized',
        'well626': 'French or Latin opening, provisional',
        'rome': 'Latin opening, provisional',
        'tacuinum': 'Scene title',
    }
    if r['book'] == 'auslasser':
        return 'Selected manuscript reading, modern taxon from filename'
    if r['book'] in {'trento1591', 'ma592', 'bologna153'}:
        return 'Reported name or plate reading, see source note'
    return modes.get(source, 'Project reading, see source note')


def main(check):
    names = {}
    plant_lines = (ROOT / 'PLANTS.md').read_text().splitlines()
    for i, line in enumerate(plant_lines, 1):
        m = re.match(r'^(\d+)\. \*\*(.*?)\*\*', line)
        if m:
            names[int(m[1])] = (m[2], f'PLANTS.md#L{i}')
    assert set(names) == set(range(1, 72))
    refs = keyed(HERBS / 'plants.tsv', 'id')
    books = keyed(HERBS / 'books.tsv', 'book')
    sources = keyed(HERBS / 'sources.tsv', 'id')
    assert set(refs) == set(sources)
    marc = keyed(HERBS / 'inputs/marciana/coverage.tsv', 'scan')
    marc_urls = keyed(VENICE / 'sources.tsv', 'path')
    carrara_dir = ROOT / 'analysis/garda-languages/books'
    with (carrara_dir / 'sources.csv').open(newline='') as f:
        carrara = {r['file']: (r, line) for line, r in enumerate(csv.DictReader(f), 2)}
    evidence = keyed(STUDY / 'evidence.tsv', 'ref')
    shelf = keyed(SHELF / 'catalogue.tsv', 'id')
    views = keyed(SHELF / 'views.tsv', 'id', 'view')
    shelf_files = keyed(SHELF / 'sources.tsv', 'local')
    old, new = [], []
    for n, k, relation, note, _ in choose('choices.txt'):
        r, s = refs[k], sources[k]
        assert s['original'] == r['original'] and s['url'] == r['url'] and r['url'].startswith('http')
        verify(r['original'], s['sha256'])
        if r['image']:
            assert (ROOT / r['image']).is_file()
        form = r['label']
        extra = {}
        if r['book'] == 'marciana':
            if 'Elenchus' in r['note']:
                form = form.split('|')[0]
            text_scan = marc[str(int(k.split('-')[1]))]['text_scan']
            t = marc[text_scan]
            src = marc_urls[str((ROOT / t['image']).relative_to(VENICE))]
            verify(t['image'], src['sha256'])
            extra = dict(rubric_scan=text_scan, rubric_local=t['image'], rubric_url=src['url'],
                         rubric_register=src['_line'])
        if k in {'carrara-072-01', 'carrara-073-01'}:
            text_scan = '071' if k == 'carrara-072-01' else '073'
            src, line = carrara[f'originals/carrara-{text_scan}.jpg']
            path = str((carrara_dir / src['file']).relative_to(ROOT))
            verify(path, src['sha256'])
            extra = dict(rubric_scan=text_scan, rubric_local=path, rubric_url=src['original'],
                         rubric_register=f'analysis/garda-languages/books/sources.csv#L{line}')
        assert form or relation in {'contrast', 'competitor', 'unlabelled'}
        old.append(dict(plant=n, id=k, relation=relation, note=note, working=names[n][0],
                        form=form, mode=mode(r), label=r['label'], common=r['common'], taxon=r['taxon'],
                        book=r['book'], title=r['title'], date=r['date'], location=r['location'],
                        status=r['status'], image=r['image'], box=r['box'], local=r['original'], url=r['url'],
                        rubric_scan='', rubric_local='', rubric_url='', rubric_register='',
                        source_note=r['note'], source_row=r['_line'], register=s['_line']))
        old[-1].update(extra)
    for n, k, relation, note, form in choose('shelf-choices.txt'):
        r = evidence[k]
        assert form in r['original'], (k, form)
        b = shelf[r['book']]
        v = views[r['book'], r['view']]
        local = str((SHELF / v['original']).relative_to(ROOT))
        sr = shelf_files[v['original'].split('#')[0]]
        verify(local, sr['sha256'])
        assert (STUDY / r['crop']).is_file()
        assert v['source_url'].startswith('http')
        new.append(dict(plant=n, ref=k, relation=relation, note=note, working=names[n][0], form=form,
                        book=r['book'], title=b['shelfmark'], origin=b['origin'], view=r['view'],
                        location=v['label'], box=r['box'], local=local, url=v['source_url'],
                        crop=str((STUDY / r['crop']).relative_to(ROOT)), observer=r['observer'],
                        confidence=r['confidence'], source_row=r['_line'], register=sr['_line']))
    combined = old + new
    by_plant = []
    for n, (name, loc) in names.items():
        subset = [r for r in combined if r['plant'] == n]
        assert any('id' in r for r in subset)
        counts = Counter(r['relation'] for r in subset)
        if counts['name'] + counts['variety']:
            result = 'candidate'
        elif counts['broader']:
            result = 'broader only'
        elif counts['ambiguous']:
            result = 'ambiguous only'
        else:
            result = 'gap'
        by_plant.append(dict(plant=n, working=name, decision=loc, result=result,
                             index=sum('id' in r for r in subset), shelf=sum('ref' in r for r in subset),
                             **{k: counts[k] for k in sorted(RELATIONS)}))
    print(Counter(r['result'] for r in by_plant))

    # Additional literal search through every recorded book, independent of the choices.
    # This flags searchable vocabulary for review, including misleading common names.
    keywords = set()
    for name, line in names.values():
        keywords.add(name)
        entry = plant_lines[int(line.split('#L')[1]) - 1]
        keywords.update(re.findall(r'(?<!\*)\*([A-Z][a-z]+)(?: [a-z]+)?\*', entry.split(' · ')[0]))
    keywords.update('Papauer Papaver Verbena Berbena Nenufar Camedreos Pimpinella Asara Bistorta'
                    ' Consolida Dragontea Iusquiamus Paris Satirion Plantago Lunaria'.split())
    regex = re.compile(r'\b(?:' + '|'.join(re.escape(x) for x in sorted(keywords)) + r')\b', re.I)
    totals = []
    for source, master, records, cols, picked in [
        ('herbal-index', books, refs, ('label', 'common', 'taxon'), old),
        ('shelf-study', shelf, evidence, ('original', 'translation'), new)
    ]:
        assert {r['book'] for r in records.values()} == set(master)
        for book, b in master.items():
            batch = [r for r in records.values() if r['book'] == book]
            hits = sum(any(regex.search(r[c]) for c in cols) for r in batch)
            selected = {r.get('id', r.get('ref')) for r in picked if r['book'] == book}
            totals.append(dict(source=source, book=book, collection=b['title'], records=len(batch),
                               literal_hits=hits, selected_records=len(selected), register=b['_line']))
        print(source, len(master), 'screened,', len({r['book'] for r in picked}), 'represented',
              len({r.get('id', r.get('ref')) for r in picked}), 'unique sources')
    write('names.tsv', old, check)
    write('shelf.tsv', new, check)
    write('coverage.tsv', totals, check)
    write('summary.tsv', by_plant, check)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    main(parser.parse_args().check)
