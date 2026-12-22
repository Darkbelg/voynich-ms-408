"""Align frozen observations to the current visual book without deciding tips."""
from pathlib import Path
import csv
import hashlib

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
A = PROJECT / 'analysis'
CURRENT = A / 'dictionary/10-review/visual/symbols/current'


def read(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')


def save(name, rows):
    with (HERE/name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def sources():
    required = {'7','43','172'}
    sources = []
    archive = {r['order']:r for r in read(A/'dictionary/10-review/corpus/sources.csv')}
    for r in read(PROJECT/'index.csv'):
        if r['order'] in required:
            rr = archive[r['order']]
            assert all(rr[k]==v for k,v in r.items())
            assert sha(PROJECT/r['file']) == r['sha256']
            sources.append({**rr,'file':'../../../'+r['file']})
    assert len(sources) == 3
    save('sources.tsv', sources)


def compare():
    cases = dict(A=7013007,B=7024016,C=43016016,D=172013011,E=172004020,F=172012001)
    photo = [*read(HERE/'initial.tsv'),*read(HERE/'later.tsv')]
    requested = []
    for row in photo:
        c = row['case']
        requested.append(str(cases[c]))
        cases[c] += 1
    keys = {r['code'] for r in read(CURRENT/'key.tsv')}
    held = {r['ink'] for r in read(CURRENT/'held.tsv')}
    locations = {}
    for r in read(CURRENT/'locations.tsv'):
        if r['ink'] in requested:
            assert r['ink'] not in locations and r['code'] in keys
            locations[r['ink']] = r
    words = {r['word']:r for r in read(CURRENT/'words.tsv') if r['scan'] in {'7','43','172'}}
    aligned = []
    for p, ink in zip(photo,requested):
        r = locations[ink]
        w = words[r['word']]
        x, y, x2, y2 = map(int,r['box'].split())
        assert x <= int(p['x_end']) and x2 >= int(p['x_start'])
        if p['case']=='D' and p['place']=='left':
            link = 'return only'
        elif p['case']=='D' and p['place']=='right2':
            link = 'first cup only'
        elif p['case']=='A' and p['place']=='right4':
            link = 'mark unresolved'
        else:
            assert p['guide'].rstrip('?ab') == r['code']
            link = 'provisional' if '?' in p['guide'] else 'aligned'
        entry = dict(case=p['case'], place=p['place'], photo=p['guide'], comparison=link)
        entry.update({k:r[k] for k in 'scan folio segment word ink aliases part code variant slants return_variant contact tentative box status'.split()})
        entry.update(held=int(ink in held),before_word=w['before'],after_word=w['after'])
        aligned.append(entry)
    save('book.tsv',aligned)


if __name__ == '__main__':
    sources()
    compare()
