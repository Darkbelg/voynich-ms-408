"""Join the two independent comparison records. Keep both judgments verbatim."""
from passages import *
import append_sites as reader
U=M/'unassigned'
reader.N=U
cases=table(U/'key.csv')
votes=[reader.votes(r,len(cases))for r in 'ab']
seen={(int(r[s+'scan']),r[s+'box'])for r in table(M/'named/key.csv')for s in ('','A','B')}
triallist=[]
scored=[]
for r in cases:
 i=int(r['trial'])
 loc={}
 for s in ('','A','B'):
  k=int(r[s+'scan']),r[s+'box']
  assert k not in seen;seen.add(k)
  pos=dict(id=keys[k],features=r[s+'features'])
  if s:
   a,b=[v[i,s] for v in votes]
   score=a['score']+b['score']
   other='A'if s=='B'else'B'
   pos.update(score=score,votes=[a,b],similarity=r[s+'similarity'])
   scored.append(dict(trial=i,task=r['task'],side=s,profile='seven'if s==r['same']else'three',score=score,similarity=pos['similarity'],other=r[other+'similarity'],id=pos['id'],base=loc['base']['id'],reader1=a['notes'].replace('/named/','/unassigned/'),reader2=b['notes'].replace('/named/','/unassigned/'),link=f'../../index.html#compareInk/{i}'))
   for note in pos['votes']:note['notes']=note['notes'].replace('/named/','/unassigned/')
  loc[s or 'base']=pos
 triallist.append(dict(i=i,task=r['task'],same=r['same'],**loc))
dump('unassigned/scores.csv',scored)
(U/'trials.js').write_text('const interiorTrials='+save(triallist)+';\n')
def contests(task):
 for a,b in zip(scored[::2],scored[1::2]):
  if task!=a['task']:continue
  if b['profile']=='seven':a,b=b,a
  yield a,b
def weaker(a,b):return float(a['similarity'])<float(b['similarity'])
def extend():
 used=set()
 for task in ('bends','slants'):
  rows=list(contests(task))
  for choice in ('seven','three'):
   count=0
   for mode in ('weaker','any','PP','NN'):
    for a,b in rows:
     if count==2:break
     i=a['trial']
     if i in used:continue
     u,v=(a,b)if choice=='seven'else(b,a)
     if mode in ('PP','NN'):
      if a['score']!=mode:continue
     elif u['score']!='FF'or v['score']=='FF'or(mode=='weaker'and not weaker(u,v)):continue
     used.add(i);count+=1
     t=cases[i-1]
     for s in ('','A','B'):
      yield choice+'-'+mode,(int(t[s+'scan']),t[s+'box']),None,str(i)+(s or 'ref')
summary=[]
for task in ('bends','slants'):
 for group in ('all','weaker'):
  v=[(a,b)for a,b in contests(task)if group=='all'or weaker(a,b)]
  c=Counter((a['score']=='FF',b['score']=='FF')for a,b in v)
  row=dict(task=task,selection=group,total=len(v),both=c[1,1],seven_only=c[1,0],three_only=c[0,1],neither=c[0,0])
  print(row)
  for j,label in enumerate(('seven','three')):
   d=Counter(pair[j]['score']for pair in v);print(label,d)
   row[label+'_unclear']=sum(n for code,n in d.items()if '?'in code)
   row[label+'_partial']=d['PP'];row[label+'_different']=d['NN']
  summary.append(row)
dump('unassigned/summary.csv',summary)
build(extend(),8,'extended.csv')
