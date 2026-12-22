"""Align the frozen reading by hand-checked ink numbers with the book's expanded inventory."""
from pathlib import Path
import csv
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
CURRENT = PROJECT / 'analysis/dictionary/10-review/visual/symbols/current'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t')


def save(name, rows):
    with (HERE/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


for line in (HERE/'first.sha256').read_text().splitlines():
    checksum, name = line.split()
    assert digest(HERE/name) == checksum
photos = [s for s in read(PROJECT/'analysis/dictionary/10-review/corpus/sources.csv') if s['order'] in ('121', '130')]
assert len(photos) == 2
for s in photos:
    s['file'] = '../../../' + s['file']
    assert digest(HERE/s['file']) == s['sha256']
save('sources.tsv', photos)

# Original line numbers in first-read.tsv, header = 1. One-to-many alignments stay explicit.
line_numbers = {
    121081: [2,3,4,5,6,7,(8,9),10,11,12,13,13,14],
    121082: [15,16,17,17,18,19,20,21,22,23],
    121083: [24,25,26,27,28,29,29,30,31],
    121084: [32,33,34,35],
    130222: [36,37,38,39],
}
notes = {
    121081001: 'The left-turning extension below the oval may be a tail.',
    121081007: 'I see a low slant and bowl under a free return here. No clear loop or descending diagonal.',
    121081009: 'Hook on foot. No clear upright eye.',
    121081011: 'Possible separate slant. I included it in the lower left of the following form.',
    121081012: 'Upper loop clear. Lower pocket doubtful.',
    121082003: 'I read as a crossing with 004. The book challenges the shaft assignment.',
    121082004: 'Low paired body of the proposed crossing at 003.',
    121082008: 'Faint separation below the cap. No convincing descending diagonal.',
    121082010: 'Loop with thick base. Lower pocket doubtful and diagonal weak or absent. Leave open.',
    121083004: 'Left slant counted separately in the book. Its contact with 005 is uncertain.',
    121083005: 'Raised swelling but cannot establish a light centre. Leave open.',
    121083007: 'Hook with projected foot. Bowl possible. No lower diagonal seen.',
    121084004: 'Right spur and two aligned portions of a descending diagonal. I prefer G54.',
}
first = dict(enumerate(read(HERE/'first-read.tsv'), 2))
loc = {int(r['ink']): r for r in read(CURRENT/'locations.tsv') if int(r['ink'])//1000 in line_numbers}
runs = {r['word']:r for r in read(CURRENT/'words.tsv') if int(r['word'])//100 in line_numbers}
inventory = subprocess.check_output(['node', 'analysis/parallel/inventory.cjs', '--mode', 'parts', '121', '130'], cwd=PROJECT, text=True)
rows = []
found = set()
for segment, seq in line_numbers.items():
    marks = [m for m in map(json.loads, inventory.splitlines()) if m['id']//1000 == segment]
    for m, n in zip(marks, seq, strict=True):
        ink = m['id']
        where = loc[ink]
        assert where['word'] == str(m['word'])
        run = runs[where['word']]
        lines = (n,) if isinstance(n,int) else n
        found.update(lines)
        assert all(first[k]['scan'] == where['scan'] for k in lines)
        g = ' / '.join(first[k]['group'] for k in lines)
        status = 'review' if ink in notes else ('tip' if g != m['code'] else 'same')
        if status == 'tip':
            assert g in ('G9a','G3a') and g[:-1] == m['code'], (ink,g,m['code'])
        rows.append(dict(scan=m['scan'], folio=where['folio'], cluster=first[lines[0]]['row_cluster'],
                         reading_file_lines=','.join(map(str,lines)), first_choice=g, ink=ink, part=m['part'],
                         book=m['code'], variant=m['variant'], whole=where['code'], slants=where['slants'],
                         aliases=where['aliases'], tentative=where['tentative'], state=m['status'],
                         box=' '.join(map(str,m['box'])), indexed_run=m['word'], break_after_run=run['after'],
                         comparison=status, comment=notes.get(ink,''),
                         viewer=f"../../reading-book/index.html#{m['scan']}/{ink}/0"))
assert found == set(first) and len(rows) == 40
save('mapping.tsv', rows)
print('Mapped all',len(first),'observations to',len(loc),'whole locations or',len(rows),'expanded positions.')
