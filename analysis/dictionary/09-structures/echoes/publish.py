from pathlib import Path
import csv,json
from collections import Counter
E=Path(__file__).parent.resolve()
def read(name):return list(csv.DictReader(open(E/(name+'.csv'))))
pairs=read('pairs')
for r in pairs:
 for k in ('id','scan','gap','second','conflict','open1','open2','scans','instances'):r[k]=int(r[k])
 del r['link']
tests=read('key')
seen=set()
for r in tests:
 t=0 if r['visible']=='left' else 3
 q,a,b=[pairs[int(r[k])-1] for k in ('base','A','B')]
 assert abs(q['scan']-a['scan'])>=5 and a['scan']==b['scan']
 assert len({v['code'][t:t+3]for v in (q,a,b)})==1
 for v in (q,a,b):
  for side in ('left','right'):
   k=v['scan'],v[side]
   assert k not in seen;seen.add(k)
 for v,method in ((a,'near'if r['nearest']=='A'else 'control'),(b,'near'if r['nearest']=='B'else 'control')):
  r[method+'Features']=''.join('1'if x==y else '0'for x,y in zip(q['code'][3-t:6-t],v['code'][3-t:6-t]))
for reader in 'ab':
 records=[line.split()for line in (E/(reader+'.txt')).read_text().splitlines()if line.strip()]
 assert len(records)==len(tests)==80
 for (num,a,b,p),t in zip(records,tests):
  assert num==t['trial']and a in 'FPN?'and b in 'FPN?'and p in 'AB=?'
  assert (p=='?')==('?'in (a,b)),num
  if a!=b and p!='?':assert p==('A'if 'FPN'.index(a)<'FPN'.index(b)else'B'),num
  t[reader+'Near'],t[reader+'Control']=(a,b)if t['nearest']=='A'else(b,a)
  t[reader+'Choice']='near'if p==t['nearest']else 'control' if p in 'AB'else p
for side in ('left','right','both'):
 v=[r for r in tests if side in (r['visible'],'both')]
 print(side,len(v),len(set(pairs[int(r['base'])-1]['scan']for r in v)))
 for k in ('aChoice','bChoice','aNear','aControl','bNear','bControl'):
  print(k,dict(Counter(r[k]for r in v)))
 print('joint',dict(Counter((r['aChoice'],r['bChoice'])for r in v)))
 for method in ('near','control'):
  c=[r[method+'Features']for r in v]
  print(method,[sum(t[i]=='1'for t in c)for i in range(3)],'all',c.count('111'))
with open(E/'scores.csv','w')as f:
 w=csv.DictWriter(f,list(tests[0]));w.writeheader();w.writerows(tests)
(E/'data.js').write_text('const echoes='+json.dumps(pairs,separators=(',',':'))+';\nconst echoTests='+json.dumps(tests,separators=(',',':'))+';\n')

