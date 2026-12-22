"""Reconcile the frozen photographic reading and current working inventory."""
import csv,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parents[2]
assert hashlib.file_digest((D/'first.md').open('rb'),'sha256').hexdigest()==(D/'first.sha256').read_text().split()[0]
def read(path):
    with (P/path).open() as f:
        yield from csv.DictReader(f,delimiter='\t' if path.endswith('tsv') else ',')
def write(file,data):
    with (D/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
sources=[x for x in read('analysis/dictionary/10-review/corpus/sources.csv') if x['order'] in ('4','46','88')]
for s in sources:
    s['file']='../../../'+s['file']
    assert hashlib.file_digest((D/s['file']).open('rb'),'sha256').hexdigest()==s['sha256']
write('sources.tsv',sources)
ink={(4,912):['G87','G3a','G87','G54','G5','G87','G54','G3a','G87','G54'],(88,88001016):['G87','G3b','G87','G54','G5','G87','G54','G3b','G87','G54'],(46,46017010):['G2','G87','G54','G4','G87','G54'],(46,46018001):['G87','G3b','G87','G54']}
preferred={(s,n+i):g for (s,n),v in ink.items() for i,g in enumerate(v)}
notes={913:'G3u possible',916:'detached arch',921:'faint diagonal, hook possible',88001020:'detached eye',88001025:'weak right side and diagonal',46017013:'left loop on crossed pair',46017015:'G9-like return possible',46018001:'after plant interruption',46018003:'top slightly open'}
book='analysis/dictionary/10-review/visual/symbols/current/'
data=[]
last=None
for r in read(book+'locations.tsv'):
    s,n=int(r['scan']),int(r['ink'])
    if (s,n) not in preferred:continue
    g=preferred[s,n]
    assert g.rstrip('ab')==r['code']
    x,y,x2,y2=map(int,r['box'].split())
    gap=x-last[1] if last and last[0]==s else ''
    data.append(dict(scan=s,folio=r['folio'],ink=n,photographic_preference=g,qualification=notes.get(n,''),book=r['code'],variant=r['variant'],tentative=r['tentative'],aliases=r['aliases'],part=r['part'],box=r['box'],gap_before_by_box=gap,indexed_run=r['word'],link=f'../../reading-book/index.html#{s}/{n}/0'))
    last=s,x2
assert len(data)==30
write('positions.tsv',data)
for r in read(book+'words.tsv'):
    if r['word'] in {x['indexed_run'] for x in data}:print(r['word'],r['before'],r['after'],r['box'])
