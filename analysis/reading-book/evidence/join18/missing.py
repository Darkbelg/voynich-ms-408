"""Can three observed pairings complete a missing fourth? This is a question about an interval."""
from .test import *

def compute(k):
 z=list(table(O/f'{k}-sites.tsv'))
 edges=defaultdict(set)
 trials=[]
 answers=[]
 for t in z:
  m=int(t['L']); w=tuple(t['sequence'].split())
  a=w[:m];b=w[m:]
  if t['actual']=='1':edges[a,b].add(int(t['band']))
  if t['actual']!='-1' and t['pair']==t['whole']=='0' and min(int(t['Lcopies']),int(t['Rcopies'])):trials.append((t,a,b))
 for f in range(7):
  left=defaultdict(set);right=defaultdict(set)
  for (a,b),gg in edges.items():
   if gg-{0,f}:left[a].add(b);right[b].add(a)
  for t,a,b in trials:
   if f!=int(t['band']):continue
   assert not b in left[a]
   def alternatives(n):
    A=[x for x in right[b] if len(a)==len(x) and a[-n:]==x[-n:]]
    B={y for y in left[a] if len(y)==len(b) and b[:n]==y[:n]}
    return int(bool(A and B)),sum(len(left[x]&B) for x in A)
   p,q=alternatives(1);r,s=alternatives(2)
   answers.append(dict(cut=k,scan=t['scan'],left=t['left'],panel='reserve' if f==0 else 'development',split=int(t['actual']),seen=int(bool(t['seen'])),one=p,three=q,both=r,inner=s,four=float(t['four'])))
 result=[]
 for panel in ('reserve','development'):
  for case in ('all','one','three','both','inner'):
   for sample in ['all','unseen']:
    g=[x for x in answers if x['panel']==panel and (case=='all' or x[case]) and (sample=='all' or not x['seen'])]
    result.append(dict(cut=k,panel=panel,case=case,sample=sample,n=len(g),splits=sum(x['split'] for x in g),four=sum(1-abs(x['split']-x['four']) for x in g),four_for=sum(x['four']==1 for x in g),four_against=sum(x['four']==0 for x in g)))
 return result,answers
if __name__=='__main__':
 results=[];records=[]
 for k in (15,'book',10,20):
  r,z=compute(k)
  results+=r;records+=z
 write(O/'missing.tsv',results)
 write(O/'unmatched.tsv',records)
