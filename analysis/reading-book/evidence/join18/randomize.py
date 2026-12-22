"""Preserve local neighbours when exchanging aligned right groups."""
from .test import *
from random import Random

def four(data):
 bins=defaultdict(set)
 for x,y in data:bins[x].add(y)
 return sum(len(k)*(len(k)-1)//2 for a,b in combinations([u for u in bins.values() if len(u)>1],2) if len(k:=a&b)>1)

def compare(k,within,passes=999):
 bins=defaultdict(list)
 for t in table(O/f'{k}-sites.tsv'):
  if t['actual']!='1':continue
  w=tuple(t['sequence'].split());m=int(t['L'])
  bins[m,len(w)-m,w[m-2:m+2]].append((w[:m],w[m:],t['band'],t['scan']))
 rng=Random('join18_'+str(k)+'_'+within)
 actual=0
 distribution=[0]*passes
 for v in bins.values():
  x=Counter(t[0] for t in v);y=Counter(t[1] for t in v)
  if min(sum(n>1 for n in x.values()),sum(n>1 for n in y.values()))<2:continue
  g=defaultdict(list)
  for a,b,band_,scan in v:g[{'all':'all','band':band_,'scan':scan}[within]].append((a,b))
  grouped=[(list(a),list(b)) for z in g.values() for a,b in [zip(*z)]]
  actual+=four([(a,b) for a,b,_,_ in v])
  fixed=[];change=[]
  for a,b in grouped:
   if len(set(a))==1 or len(set(b))==1:fixed.extend(zip(a,b))
   else:change.append((a,b))
  if not change:
   base=four(fixed)
   distribution=[v+base for v in distribution]
   continue
  for i in range(passes):
   pairs=fixed.copy()
   for a,b in change:
    rng.shuffle(b)
    pairs.extend(zip(a,b))
   distribution[i]+=four(pairs)
 assert actual==sum(x['cut']==str(k) and x['four']=='1' for x in table(O/'sets.tsv'))
 z=sorted(distribution)
 row=dict(cut=k,within=within,actual=actual,trials=passes,average=round(mean(z),3),low=z[24],median=z[499],high=z[974],ge=sum(x>=actual for x in z),le=sum(x<=actual for x in z))
 print(row,flush=True)
 return row
if __name__=='__main__':write(O/'random.tsv',[compare(k,within) for k in (15,'book',10,20) for within in ['all','band','scan']])
