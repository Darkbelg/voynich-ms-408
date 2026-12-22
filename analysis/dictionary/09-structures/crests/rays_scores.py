from rays import *
keys=table(R/'key.csv')
for reader in 'ab':
 codes={}
 for j,line in enumerate((R/'votes'/f'{reader}.txt').read_text().splitlines(),1):
  sheet,*v=line.split()
  assert int(sheet)==j and len(v)==(12 if j==23 else 20)
  for t,c in enumerate(v,1):
   assert re.fullmatch('[BHN?][012?][ON?][BLRN?][RLPN?][012?][DN?]',c)
   codes[sheet,str(t)]=c
 for r in keys:r[reader]=codes[r['sheet'],r['item']]
conflict={r['id']for r in read(M/'corrections.tsv')}
for r in keys:
 r['why']='reference'if r['scan']=='122'and r['id'] in ('10406','10415')else 'duplicate'if r['id']=='27321'else 'reviewed'if r['id']in conflict else ''
write('rays/observations.csv',keys)
print(Counter(r['why']for r in keys),sum(r['a']==r['b']for r in keys))
def matches(r,ref):
 for label,idx in [('all','0123456'),('no high','012356'),('no counts','02346'),('neither','0236')]:
  if all(r['a'][i]==r['b'][i]==ref['a'][i]==ref['b'][i]!='?'for i in map(int,idx)):yield label
out=[]
for ref in keys:
 if ref['why']!='reference':continue
 print(ref['id'],ref['a'],ref['b'])
 for r in keys:
  if r['why']:continue
  for m in matches(r,ref):out.append(dict(ref=ref['id'],feature=m,**r))
 for m in ('all','no high','no counts','neither'):
  g=[r for r in out if r['ref']==ref['id']and r['feature']==m]
  print(m,len(g),Counter(r['section']for r in g))
if out:write('rays/parallels.csv',out)
from lines import build
def jobs():
 seen=set()
 for ref in ('10406','10415'):
  for section in '12345':
   for m in ('all','no high','no counts','neither'):
    r=next((v for v in out if v['ref']==ref and v['section']==section and v['feature']==m),None)
    if not r:continue
    if r['id']in seen:break
    seen.add(r['id'])
    b=boxes[addr(r)];w,h=size(b)
    yield C,200+len(seen),int(r['scan']),b,w//2,h//2,(0,0,w,h),''
    break
build(list(jobs()),'rays.csv')
