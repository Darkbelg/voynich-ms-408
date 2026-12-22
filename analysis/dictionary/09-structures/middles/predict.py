"""Cross-page forecasts, separate the two tasks and retain ties and misses."""
from assemble import *
import math
rows=table(M/'observations.csv')
def outcome(r):return min(2,int(r['count']))
def tags(r):
 z=r['section'];p=r['profile'][:3];w=int(r['width'])//40
 return dict(pool=(),layout=(z,),width=(z,w),features=(z,p),combined=(z,w,p))
def pred(ps):return max(range(3),key=ps.__getitem__)
def distribution(counts,prior):
 return [(v+10*p)/(sum(counts)+10)for v,p in zip(counts,prior)]
def forecast(target):
 cases=[r for r in rows if r['target']==target and not r['why']]
 counts=defaultdict(lambda:[0]*3)
 for r in cases:
  if r['partition']!='fit':continue
  for k,key in tags(r).items():counts[k,key][outcome(r)]+=1
 print(target,Counter(r['partition']for r in cases))
 for r in cases:
  if r['partition']!='test':continue
  probs={}
  for k,key in tags(r).items():
   c=counts[k,key]
   if k=='pool':probs[k]=[(z+1)/(sum(c)+3)for z in c]
   else:probs[k]=distribution(c,probs[{'layout':'pool','width':'layout','features':'layout','combined':'width'}[k]])
  y=outcome(r)
  for k,ps in probs.items():
   yield dict(id=r['id'],scan=r['scan'],box=r['box'],task=target,model=k,observed=y,predicted=pred(ps),correct=int(y==pred(ps)),bits=-math.log2(ps[y]),p0=ps[0],p1=ps[1],p2plus=ps[2],link=r['local'])
def stats(task,model,group,scan='total'):
 return dict(task=task,model=model,scan=scan,n=len(group),hits=sum(r['correct']for r in group),bits=sum(r['bits']for r in group)/len(group),zero=sum(r['observed']==0 for r in group),one=sum(r['observed']==1 for r in group),two_plus=sum(r['observed']==2 for r in group))
def predict():
 cases=[r for k in ('bends','slants')for r in forecast(k)]
 dump('predictions.csv',cases)
 by=defaultdict(list)
 for r in cases:
  by[r['task'],r['model'],'total'].append(r)
  by[r['task'],r['model'],r['scan']].append(r)
 scores=[stats(t,m,v,n) for (t,m,n),v in by.items()]
 dump('performance.csv',scores)
 for r in scores:
  if r['scan']=='total':print(*r.values())
 test={addr(r):r for r in rows if r['partition']=='test'and not r['why']}
 model={addr(r):r for r in cases if r['model']=='combined'}
 compare=[]
 for edge in table(D/'outlines/crossings.csv'):
  n=int(edge['scan']);a,b=[test.get((n,edge[k]))for k in ('left','right')]
  if not a or not b or a['profile']!=b['profile']or a['target']!=b['target']:continue
  for s,t,order in ((a,b,'increasing'),(b,a,'decreasing')):
   compare.append(dict(scan=n,order=order,source=s['id'],target=t['id'],task=t['target'],source_count=outcome(s),observed=outcome(t),combined=model[addr(t)]['predicted'],model_hit=model[addr(t)]['correct'],copy_hit=int(outcome(s)==outcome(t)),gap=edge['gap'],link=t['local']))
 if compare:dump('adjacent.csv',compare)
 for k in ('bends','slants'):
  for order in ('increasing','decreasing'):
   chosen=[r for r in compare if r['task']==k and r['order']==order]
   print(k,order,len(chosen),sum(r['model_hit']for r in chosen),sum(r['copy_hit']for r in chosen))
if __name__=='__main__':predict()
