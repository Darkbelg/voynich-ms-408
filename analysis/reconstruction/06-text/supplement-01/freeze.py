"""One targeted export and integrity gate. Run inside the independent supplement."""
from assemble import *
from pathlib import Path
import re
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024**2),b''):h.update(b)
 return h.hexdigest()
def verify():
 assert not Path('frozen.sha256').exists()
 index={int(r['order']):r for r in read('../../../../index.csv') if int(r['order']) in safe}
 for s,t in sources.items():
  r=index[s]
  assert t['sha256']==r['sha256'] and t['yale']==r['yale_original_url'] and Path(t['local'])==Path('../../../..')/r['file'] and Path(t['local']).is_file()
 for t in read('inputs.csv'):assert digest(t['local'])==t['sha256']
 for md in ['report.md','local.md']:
  for p in re.findall(r'\]\(([^)]+)\)',Path(md).read_text()):
   if not p.startswith('https:') and p!='frozen.sha256':assert Path(p).exists(),p
 for t in read('assignment.csv'):
  s=int(t['scan']);assert s in safe and t['reader'] in pairs[s]
 for a,b in set(tuple(t) for t in pairs.values()):
  seq=lambda k:[r['scan'] for r in sorted(read('assignment.csv'),key=lambda v:int(v['position'])) if r['reader']==k]
  assert seq(a)==seq(b)[::-1]
 def tsv(p):
  with open(p) as f:
   reader=csv.DictReader(f,delimiter='\t')
   assert reader.fieldnames==head
   return list(reader)
 raw={r['raw']:tsv(r['raw']) for r in read('ledger.csv')}
 exp=tsv('new-spans.tsv');prov=read('provenance.csv')
 ids=set();keys=set()
 assert sum(map(len,raw.values()))==len(exp)==len(prov)
 for i,(r,t) in enumerate(zip(exp,prov),2):
  s=int(r['scan']);a=r['reader'];k=(s,a,r['line'],r['order']);assert k not in keys;keys.add(k)
  assert i==int(t['export_row']) and a in pairs[s] and t['reader']==a and t['scan']==r['scan'] and not None in r
  p,j=t['raw_file'],int(t['raw_row']);assert (p,j) not in ids;ids.add((p,j))
  assert raw[p][j-2]==dict(r,line=t['raw_line'],order=t['raw_order'])
  assert t['plates'] and all(Path(n).is_file() for n in t['plates'].split()+[t['context']])
  assert not r['gap_px'] or (int(r['gap_px'])>0 and int(r['order'])>1 and t['side']=='preceding left')
 for t in read('coverage.csv'):
  assert None not in t and None not in t.values()
  if t['scope']=='dense':assert int(t['paired_rows'])+int(t['single_rows'])+int(t['neither_rows'])==int(t['target_rows'])
  if t['split']=='test':assert t['scope']=='excluded' and not t['source']
 for t in read('support-totals.csv'):
  assert sum(int(t[k]) for k in t if k.endswith('_px'))==int(t['x1'])-int(t['x0'])
 for t in read('pending.csv'):
  assert None not in t and t['continuation'] and split[int(t['scan'])]=='development'
  x,y,X,Y=bounds([t]);assert x<X and y<Y
 prior=Path('../frozen.sha256').read_text().splitlines()
 assert len(prior)==662
 for l in prior:
  h,p=l.split('  ',1);assert digest(Path('..')/p)==h,p
 print('verified previous files',len(prior),'export rows',len(exp),'sources',len(index))
 paths=sorted(p for p in Path('.').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
 Path('frozen.sha256').write_text(''.join(f'{digest(p)}  {p}\n' for p in paths))
 print('supplement files',len(paths),'manifest',digest('frozen.sha256'))
if __name__=='__main__':verify()
