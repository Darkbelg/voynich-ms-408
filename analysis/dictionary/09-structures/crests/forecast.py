"""Cross-page prediction and the reverse comparison. No thresholds selected from outcomes."""
from collect import *
import math
def model(rows,task):
 cats='01'if task=='mark'else 'AODUXSBCTZ'
 def target(r):return r['marked']if task=='mark'else r['profile'][2]
 def keys(r):
  z=r['section'];w=int(r['width'])//40
  yield 'pool',(),None
  yield 'layout',(z,),'pool'
  yield 'width',(z,w),'layout'
  if task=='end':yield 'raised',(z,w,r['marked']),'width'
  else:
   k=z,w,r['features']
   yield 'combined',k,'width'
   for side in ('left','right'):
    if r[side+'_edge']:yield side,k+(r[side+'_edge'],),'combined'
 counts=defaultdict(Counter)
 for r in rows:
  if r['stage']=='fit':
   for m,k,_ in keys(r):counts[m,k][target(r)]+=1
 for r in rows:
  if r['stage']!='test':continue
  dist={};actual=target(r)
  for m,k,prior in keys(r):
   c=counts[m,k]
   den=sum(c.values())
   dist[m]=p={v:(c[v]+(10*dist[prior][v]if prior else 1))/(den+(10 if prior else len(cats)))for v in cats}
   guess=max(cats,key=p.__getitem__)
   yield dict(id=r['id'],scan=r['scan'],box=r['box'],task=task,model=m,actual=actual,guess=guess,hit=int(guess==actual),bits=-math.log2(p[actual]),n_fit=den,probabilities=save(p),link=r['link'])
def analyze(trials,allrows):
 pred={(r['id'],r['task'],r['model']):r for r in trials}
 out=[]
 for t,pairs in [('mark',[('pool','width'),('layout','width'),('width','combined'),('combined','left'),('combined','right')]),('end',[('pool','width'),('layout','width'),('width','raised')])]:
  for s,m in pairs:
   sets=defaultdict(list)
   for b in trials:
    if b['task']!=t or b['model']!=m:continue
    a=pred[b['id'],t,s]
    for g in ('total','scan'+b['scan'],'section'+allrows[b['id']]['section']):sets[g].append((a,b))
   for g,v in sets.items():
    pagescores=Counter()
    for a,b in v:pagescores[a['scan']]+=b['hit']-a['hit']
    row=dict(task=t,base=s,rule=m,group=g,total=len(v),base_hits=sum(a['hit']for a,b in v),rule_hits=sum(b['hit']for a,b in v),base_only=sum(a['hit']>b['hit']for a,b in v),rule_only=sum(a['hit']<b['hit']for a,b in v),base_bits=sum(a['bits']for a,b in v)/len(v),rule_bits=sum(b['bits']for a,b in v)/len(v),up=sum(x>0 for x in pagescores.values()),down=sum(x<0 for x in pagescores.values()),tied=sum(x==0 for x in pagescores.values()))
    out.append(row)
    if g=='total':print(*row.values())
 write('performance.csv',out)
 for check in ('all','clear second','agreed new','no second'):
  a=[];b=[];c=[]
  for r in allrows.values():
   if r['why']or r['stage']!='test':continue
   v=mark(r['second'])
   if check=='clear second'and not(v and r['second'].startswith('LN')):continue
   if check=='agreed new' and (not v or v!=r['marked']or not r['second'].startswith('LN')):continue
   if check=='no second'and r['second']:continue
   y=v if check=='clear second'else r['marked']
   a.append(int(y));b.append(pred[r['id'],'mark','width']['guess']==y);c.append(pred[r['id'],'mark','combined']['guess']==y)
  print(check,len(a),sum(a),sum(b),sum(c))
 return pred
def neighbours(rows,pred):
 groups=[];unresolved=Counter()
 for a in rows.values():
  b=rows.get(a['right'])
  if a['stage']!='test'or not a['features']or not b or a['features']!=b['features']or a['profile'][0]!='B':continue
  if a['why']or b['why']:
   unresolved[a['why']or b['why']]+=1
   continue
  v=dict(scan=a['scan'],left=a['box'],right=b['box'],one=a['id'],two=b['id'],features=a['features'],a=a['first'],b=b['first'],matched=int(a['marked']==b['marked']),predict_left=pred[a['id'],'mark','combined']['hit'],predict_right=pred[b['id'],'mark','combined']['hit'],link=a['link'])
  groups.append(v)
 groups.sort(key=lambda r:(int(r['scan']),list(map(int,r['left'][1:].split('.')))))
 if groups:write('pairs.csv',groups)
 print('pairs',len(groups),'match, model left, model right',*[sum(r[k]for r in groups)for k in ('matched','predict_left','predict_right')],unresolved)
 return groups
def select(rows,pred,pairs):
 result=[]
 def add(reason,ids):
  for i in ids[:3]:
   v=rows[i]
   result.append(dict(reason=reason,id=i,scan=v['scan'],box=v['box'],link=v['link']))
 add('change',[r['one']for r in pairs if not r['matched']])
 add('both marked',[r['one']for r in pairs if r['matched']and mark(r['a'])=='1'])
 for direction,reason in [(1,'gain'),(-1,'loss')]:
  add(reason,[i for i in rows if (i,'mark','width')in pred and pred[i,'mark','combined']['hit']-pred[i,'mark','width']['hit']==direction][:1])
 add('contact',[i for i,r in rows.items()if r['stage']=='test'and not r['why']and r['second'].startswith('LN')and mark(r['second'])==r['marked']=='1'and {r['first'][3],r['second'][3]}=={'J','G'}])
 write('examples.csv',result)
if __name__=='__main__':
 rows=table(C/'observations.csv')
 cases=[r for r in rows if not r['why']]
 byid={r['id']:r for r in rows}
 print('partition',Counter(r['stage']for r in cases))
 trials=[r for t in ('mark','end')for r in model(cases,t)]
 write('predictions.csv',trials)
 pred=analyze(trials,byid)
 select(byid,pred,neighbours(byid,pred))
