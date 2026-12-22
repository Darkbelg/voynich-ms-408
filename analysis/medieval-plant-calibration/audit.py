"""Reconcile the two exports without invoking the builders or changing their files."""
import csv, re
from collections import defaultdict, Counter
from pathlib import Path
def groups(file):
 out=defaultdict(list)
 with open('../../'+file,encoding='utf-8-sig') as f:
  for row in list(csv.reader(f))[1:]:
   out[tuple(row[:2])].append(row)
 return out
def table(file):
 return [line.strip().split('|') for line in Path('../'+file).read_text().splitlines() if line.strip()]
old=groups('Plant matches.csv')
new=groups('Historical plant matches.csv')
assert old.keys()==new.keys()
original={}
revised={}
extra={}
for batch in ['early','middle','late']:
 for n,p,feat,*opts in table(batch+'.psv'):
  original[n,p]=[(opts[i+1],int(opts[i+2])) for i in [0,4,8]]
 for n,p,a,b,c,*_ in table('historical/'+batch+'.psv'):
  revised[n,p]=list(map(int,[a,b,c]))
 for n,p,name,t,s,why in table('historical/'+batch+'.extra'):
  extra[n,p]=(t,int(s))
for i,row in zip([j for j in range(1,68) if j!=39],table('fragments.psv')):
 original[i]=[(row[k],int(row[k+1])) for k in (4,8)]
shapes={k:t for k,_,t,_ in table('shapes.txt')}
for line in Path('../details.txt').read_text().splitlines():
 i,x,y,w,h,a,b,_=line.split(' ',7)
 original[int(i)]=[(shapes[m[1]],int(m[2])) for m in (re.fullmatch('([a-z]+)([0-9]+)',z) for z in [a,b]) if m and int(i)!=217]
for batch in ['roots','leaves']:
 for i,a,b,*_ in table('historical/'+batch+'.psv'):
  revised[int(i)]=[int(x) for x in [a,b] if x]
counts=Counter()
defer={'American analogue','Access uncertain','Form uncertain'}
for key,rows in old.items():
 f,p=key
 k=int(p[1:]) if p.startswith('#') else (rows[0][11],p.replace(' panel',''))
 before=[(r[6],int(r[7])) for r in rows if r[7]]
 assert before==original[k] and len(before)==len(revised[k]),key
 now=[(r[9],int(r[10])) for r in new[key] if r[10]]
 if not before:
  assert not now and k==217
  continue
 assert before==sorted(before,key=lambda z:-z[1])
 ctx={r[9]:r[13] for r in new[key]}
 proposed=list(zip([t for t,s in before],revised[k]))
 if k in extra:proposed.append(extra[k])
 assert sorted(proposed,key=lambda z:(ctx[z[0]] in defer,-z[1]))==now,key
 assert {r[9]:int(r[11]) for r in new[key] if r[11]}==dict(before)
 counts.update(subjects=1,old=len(before),new=len(now),changed=before[0][0]!=now[0][0],
               lower_than_visual_max=now[0][1]<max(z[1] for z in now))
 if f in ['f1v','f29r','f41v']:print(f,before,'->',now)
print(dict(counts))
