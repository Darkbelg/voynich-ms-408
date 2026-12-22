"""Cross-check release locally. Run once all files have been filed, before hashing."""
from pathlib import Path
import csv,re,hashlib
from PIL import Image, ImageChops
from urllib.parse import unquote
def rows(p,sep=','):
 with open(p,encoding='utf8') as f:
  return list(csv.DictReader(f,delimiter=sep))
index={r['order']:r for r in rows('sources/index.csv')}
assert set(index)=={'139','140','147','148'}
nav={r['scan']:r for r in rows('sources/post-validation-navigation.csv')}
assert set(nav)==set(index)
pairs={(r['reader'],r[name]) for r in rows('sources/pairs.csv') for name in ['first','second']}
assert pairs=={(r,s) for r in ['01','02'] for s in ['139','140']}|{(r,s) for r in ['05','06'] for s in ['147','148']}
for s,r in index.items():
 p=Path('../../../..')/r['file']
 assert p.is_file() and p.stat().st_size==int(r['bytes'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 with Image.open(p) as im:
  assert im.size==(int(nav[s]['right']),int(nav[s]['bottom']))
  for f in [*Path('readers').glob('*/'+s+'_*.png'),*Path('lead').glob(s+'_*.png')]:
   if 'context' in f.name:continue
   coords=list(map(int,f.stem.split('_')[1:]))
   with Image.open(f) as crop:
    ref=im.crop(coords).convert('RGB')
    assert ref.size==crop.size and not ImageChops.difference(ref,crop.convert('RGB')).getbbox(),f
for m in Path('.').rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',m.read_text()):
  if link.startswith('https://'):continue
  p=m.parent/unquote(link.split('#')[0])
  assert p.is_file(),(m,link)
table=rows('spans.tsv','\t')
assert list(table[0])=='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
assert {(r['reader'],r['scan']) for r in table}==pairs
assert {r['scan'] for r in rows('coverage.csv')}==set(index)
assert len(rows('ledger.csv'))==4
assert len(rows('locations.csv'))==len(table)
for r in table:
 s=r['scan'];g=nav[s]
 assert None not in r and None not in r.values() and r['observed'].strip() and r['status'].strip(),r
 assert g['panel']==r['panel'] and r['order'].isdecimal(),r
 assert 0<=int(r['x0'])<int(r['x1'])<=int(g['right']) and 0<=int(r['y0'])<int(r['y1'])<=int(g['bottom']),r
 assert not r['gap_px'] or r['gap_px'].isdecimal(),r
for r in rows('locations.csv'):
 assert Path(r['file']).is_file()
 if r['context_crop']:assert Path(r['context_crop']).is_file()
print(len(table),'rows,',len(pairs),'assignments. Source hashes, exact crops, geometry, local Markdown links and table checks passed.')
from collections import Counter
assignments=Counter((r['reader'],r['scan'],r['line'],r['order']) for r in table)
assert all(i==1 for i in assignments.values()),assignments.most_common(3)
counts=Counter((r['scan'],r['reader']) for r in table)
trace=rows('locations.csv')
assert len({(r['file'],r['source_row']) for r in trace})==len(table)
for n in index:
 r=next(c for c in rows('coverage.csv') if c['scan']==n)
 assert all(int(k)==counts[n,a] for a,k in zip(r['readers'].split('|'),r['spans'].split('|')))
 assert Path(r['tiff']).is_file() and Path(r['audit']).is_file() and all(Path(p).is_file() for p in r['notes'].split('|'))
 for a in r['readers'].split('|'):
  cells=[p for p in rows('footprints.csv') if p['reader']==a and p['scan']==n]
  assert sum((int(t['x1'])-int(t['x0']))*(int(t['y1'])-int(t['y0'])) for t in cells)==int(index[n]['width'])*int(index[n]['height'])
  assert all(Path(file).is_file() for c in cells if c['native_context']!='overview only' for file in c['native_context'].split('|'))
for rd in rows('ledger.csv'):
 for k in ['task','first_notes','second_notes','first_raw','second_raw']:
  assert Path(rd[k]).is_file(),rd
print('Unique keys and provenance, per-reader coverage, ledger links and full footprint partitions checked.')
