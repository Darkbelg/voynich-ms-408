"""Preserve disagreements. The two sides of a head have separate verdicts."""
from prepare import *
def load():
 key=read('key.tsv')+read('additional.tsv')
 votes={}
 for batch in range(1,10):
  for who in 'ab':
   path=here/f'readings/{batch}{who}.txt'
   seen=0
   for line in path.read_text().splitlines():
    if not line.strip() or line.lstrip().startswith('#'):continue
    plate,*answers=line.split()
    assert len(answers)==sum(r['batch']==str(batch) and r['plate']==str(int(plate)) for r in key),(path,plate,len(answers))
    for j,ans in enumerate(answers):
     assert len(ans)==2 and set(ans)<=set('NRP?'),(path,plate,j,ans)
     k=batch,int(plate),j+1,who
     assert k not in votes
     votes[k]=ans;seen+=1
   assert seen==sum(int(r['batch'])==batch for r in key),(path,seen)
 for r in key:
  r['a'],r['b']=[votes[int(r['batch']),int(r['plate']),int(r['tile']),who] for who in 'ab']
  r['left'],r['right']=[x if x==y else '-' for x,y in zip(r['a'],r['b'])]
  r['next']=r['suffix'][:1] or '|'
  r['last']=r['prefix'][-1:] or '|'
  r['start']=int(r['before']=='start')
  r['exact']={A:'A',B:'B','◇'+A:'DA','◇'+B:'DB'}.get(r['signs'],'')
 return sorted(key,key=lambda r:int(r['ink']))
def summary(data,key):
 c=defaultdict(Counter)
 for r in data:c[r[key]][r['left']]+=1
 for k,v in sorted(c.items(),key=lambda x:-sum(x[1].values()))[:15]:
  n=v['R']+v['N'];print(k or 'empty',sum(v.values()),v['R'],n,round(100*v['R']/max(1,n),1))
if __name__=='__main__':
 data=load()
 primary=[r for r in data if r['sample']!='supplement']
 print('whole',len(data),'primary',len(primary));print(Counter((r['a'][0],r['b'][0]) for r in data))
 for s in ('prefix','next','last','start'):print(s);summary(primary,s)
 for name in ('first','second','supplement'):
  print(name)
  summary([r for r in data if r['sample']==name and r['prefix'] in ('▲','◇▲')],'prefix')
 summary([r for r in data if r['exact']],'exact')
 assert len(data)==1708
 save('merged.tsv',data)
