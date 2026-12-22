"""Run once in the release directory after readers finish."""
from assembly import *
import re
from PIL import ImageChops
target=Path('frozen.sha256')
assert not target.exists()
assert {s['order'] for s in sources}=={'69','70','79','80','87','88'}
raw=read('raw.tsv');spans=read('spans.tsv');prov=read('provenance.csv')
assert len(raw)==len(prov)==1343 and len(spans)==1320
src={p['source']:read(p['source']) for p in prov}
gg={(r['reader'],r['scan'],r['line'],r['after']):r for r in read('reader-gaps.csv')}
assert len(gg)==16
for i,(d,p) in enumerate(zip(raw,prov),2):
 assert d==src[p['source']][int(p['row'])-2] and i==int(p['raw_row'])
 assert p['context'] and all(Path(f).exists() for f in p['context'].split())
 if p['held']:assert not p['spans_row'];continue
 q=spans[int(p['spans_row'])-2]
 k=tuple(d[v] for v in ('reader','scan','line','order'))
 assert q==(dict(d,gap_px='48',status='reader correction / see 05 report') if k==('05','79','2','2') else d)
 if q['gap_px']:
  g=gg.pop(k);x,y,X,Y=bounds(g);assert int(q['gap_px'])==X-x and g['raw_gap']==d['gap_px']
  assert int(d['y0'])<=y<Y<=int(d['y1'])
assert not gg
assert {int(p['spans_row']) for p in prov if p['spans_row']}==set(range(2,len(spans)+2))
print('All source mappings, corrections, contexts and gap widths verified')
links=[(p,a.split('#')[0]) for p in Path('.').rglob('*.md') for a in re.findall(r'\]\(([^)]+)\)',p.read_text()) if not a.startswith('https://')]
bad=[(p,a) for p,a in links if a!=str(target) and not (p.parent/a).is_file()]
assert not bad,bad
print(len(links),'offline links including manifest')
hashes={}
for f in sources:
 n=f['order'];source=f['local'];h=sha(source);assert h==f['sha256']
 hashes[source]=h
 with Image.open(source) as im:
  W,H=im.size
  for t in read('strips.csv')+regions+read('extra.csv'):
   if t['scan']!=n:continue
   with Image.open(t['file']) as image:
    assert not ImageChops.difference(im.crop(bounds(t)),image).getbbox(),t['file']
  c=next(d for d in read('coverage.csv') if d['scan']==n)
  assert sum(int(c[k]) for k in ('both_px','one_px','local_unboxed_px','outside_px'))==W*H
  for path,k in [('single.csv','one_px'),('outside.csv','outside_px'),('unboxed.csv','local_unboxed_px')]:
   boxes=[d for d in read(path) if d['scan']==n]
   assert sum((X-x)*(Y-y) for x,y,X,Y in map(bounds,boxes))==int(c[k])==mask(boxes,(H,W)).sum()
print('Six original SHA-256 values, native strips, primary and extra crops, disjoint coverage verified')
files=sorted(p for p in Path('.').rglob('*') if p.is_file())
assert not any('tmp.' in str(p) or '__pycache__' in str(p) for p in files)
hashes.update({str(p):sha(p) for p in files})
target.write_text(''.join(f'{h}  {p}\n' for p,h in hashes.items()))
print('Manifest',len(hashes),'entries',sha(target))
