"""Audit matrix, ranks and local image references and make a source key for each sheet."""
import hashlib
from pathlib import Path
import numpy as np
from order import matrix,rank
from screen import OUT,ROOT,HERB,SHELF,Y,P,BOOKS,rows
from plates import plates

assert len(set(y['id'] for y in Y))==372
assert len(set((p['id'],p['view']) for p in P))==2854
assert sum(int(r['pairs']) for r in rows(OUT/'coverage.tsv'))==matrix.size
assert len(rows(OUT/'windows.tsv'))==4276
assert len(rows(OUT/'order.tsv'))==28
assert len(rows(OUT/'control.tsv'))==166
for y in rows(OUT/'yale.tsv'):
    assert (ROOT/y['image']).is_file()
    assert hashlib.sha256((HERB/'views'/(y['id']+'.jpg')).read_bytes()).hexdigest()==y['jpg_sha256']
for p in P:
    assert (SHELF/p['image']).is_file() and (SHELF/p['original'].split('#')[0]).is_file()

forward,reverse=rank(matrix,1),rank(matrix,0)
records=rows(OUT/'ranks.tsv')
indices={y['id']:i for i,y in enumerate(Y)}
col={(p['id'],p['view']):j for j,p in enumerate(P)}
expected=set()
for b in BOOKS:
    js=np.array([j for j,p in enumerate(P) if p['id']==b])
    order=rank(matrix[:,js],1)
    for i,k in zip(*np.where(order<=10)):
        expected.add((i,js[k],order[i,k]))
for r in records:
    i,j=indices[r['id']],col[r['book'],r['view']]
    expected.remove((i,j,int(r['book_rank'])))
    assert int(r['global_rank'])==forward[i,j] and int(r['reverse_rank'])==reverse[i,j]
    assert float(r['score'])==matrix[i,j]
assert not expected

text=['# Sheet sources','',
      'View numbers start at 1. Pixel boxes give left, top, right and bottom on the linked scan. '
      'For PDFs the scan link opens the embedded JPEG. '
      'See [source records](../../manuscript-shelf/sources.tsv), [Yale index](../../../index.csv) '
      'and [image hashes](plates.tsv).','']
for s in plates:
    text.extend([f'## [{s}]({s}.jpg)','', '| Row | Column | Image | Pixels | Source |',
                 '|---:|---:|---|---|---|'])
    assert (OUT/(s+'.jpg')).is_file()
    for r in rows(OUT/'plates.tsv'):
        if r['sheet']==s:
            assert (ROOT/r['local']).is_file()
            text.append('| {row} | {col} | [{label}](../../../{local}) | {box} | [original]({url}) |'.format(**r))
    text.append('')
(OUT/'SOURCES.md').write_text('\n'.join(text))
print(f'Verified {matrix.size:,} scores, {len(records):,} ranks, {len(plates)} sheets.')
