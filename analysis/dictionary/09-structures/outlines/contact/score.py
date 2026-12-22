from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pairing import *
C=T/'contact'
a,b=[read(C/(k+'.tsv')) for k in ('a','b')]
cases=read(C/'key.csv',',')
assert len(a)==len(b)==len(cases)==79
counts=defaultdict(Counter)
layout=read(A/'mapping/coverage.csv',',')
ref=[]
for j,(r,u,v) in enumerate(zip(cases,a,b),1):
 assert int(r['item'])==int(u['item'])==int(v['item'])==j
 for q in (u,v):assert q['score'] in ('Y','N','A','?') and q['observation'] and None not in q
 vote=u['score']+v['score'];counts[r['selection']][vote]+=1
 r.update(votes=vote,one=u['observation'],two=v['observation'])
with open(C/'sites.tsv','w')as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split())
 for i,r in enumerate(sorted(cases,key=lambda r:r['votes']!='YY')):
  n=int(r['scan']);j=int(r['item'])
  outcome={'YY':'Visible continuation','NN':'Separation','AA':'Crossing from elsewhere'}.get(r['votes'],'Unresolved')
  role='example'if r['votes']=='YY'else 'uncertain'if outcome=='Unresolved'else 'counter'
  w.writerow(['contact',n,*rect(r),0,role,outcome+' · A '+r['one'],'B '+r['two']+' Compare both sides of '+r['left']+' and '+r['right']+'.',
   f"Middle row near y{r['y']}, interval x{r['x']}–{r['u']}, item {j}",layout[n-1]['layout'],
   "Selected by "+r['selection']+". A crossing can belong entirely to one side. This wider cut includes the intervening ink and some of both windows."])
  r['link']=f'../../index.html#entry/outlines-contact-contact/{i}'
  ref.append([n,r['left'],r['right'],j,int(r['x']),int(r['u']),int(r['y']),r['votes']])
 for r in read(C/'details.tsv'):w.writerow(list(r.values()))
with open(C/'decisions.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=cases[0]);w.writeheader();w.writerows(cases)
(C/'locations.js').write_text('const gapsRead='+save(ref)+';')
print(dict(counts))
