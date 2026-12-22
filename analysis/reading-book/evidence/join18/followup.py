"""Secondary controls and inverse lookup."""
from .test import *
from functools import lru_cache
import gzip, hashlib

def tipchange(a,b):
 diff=[(x,y) for x,y in zip(a,b) if x!=y]
 return len(diff)==1 and set(diff[0])=={'G3a','G3b'}

def stratify(rows,fields):
 g=defaultdict(list)
 for r in rows:g[tuple(r[k] for k in fields)].append(r)
 return g

def dec(x):return round(x,5)
def score(k,sites):
 result=[]
 for (p,),group in stratify(sites,['panel']).items():
  for label,pred in [('all',lambda t:True),('unseen',lambda t:not t['seen']),('different',lambda t:int(t['diff_pair'])+int(t['diff_whole'])>0),('length7',lambda t:int(t['L'])+int(t['R'])>=7)]:
   t=[x for x in group if pred(x) and x['actual']!='-1' and (int(x['pair'])+int(x['whole']))>0]
   if label=='different':
    t=[dict(x,pair_vote=vote(int(x['diff_pair']),int(x['diff_whole']))) for x in t]
   def fit(h,m):return mean(1-abs(float(y[m])-int(y['actual'])) for y in h)
   for label2,fields in [('event',[]),('scan',['scan']),('string',['sequence','L']),('truth',['actual'])]:
    d=stratify(t,fields)
    result.append(dict(cut=k,panel=p,sample=label,weight=label2,groups=len(d) if fields else len(t),questions=len(t),**{m:dec(mean(fit(z,m) for z in d.values())) for m in ['pair_vote','two','four']}))
 return result

def swaps(k,index):
 ss=[]; keytips=[]
 for x in table(O/f'{k}-swap.tsv'):
  a=index[x['first']];b=index[x['second']]
  m=int(a['L']); w=a['sequence'].split();v=b['sequence'].split()
  assert (w[m-1:m+1]==v[m-1:m+1] and len(w)==len(v) and m==int(b['L']))
  assert x['ab']==a['pair'] and x['cd']==b['pair']
  hit=lambda i:int(x[i])>0
  z=dict(x,panel=a['panel'],same=int(a['scan']==b['scan']),four=int(w[m-2:m+2]==v[m-2:m+2]),
   tagL=int(tipchange(w[:m],v[:m])),tagR=int(tipchange(w[m:],v[m:])),
   unique=tuple(sorted([a['sequence'],b['sequence']]))+(m,),seen=bool(a['seen'] or b['seen']),
   both=int(hit('ab') and hit('cd') and not (hit('ad') or hit('cb'))),
   opposite=int(hit('ad') and hit('cb') and not (hit('ab') or hit('cd'))))
  ss.append(z)
  if z['tagL'] or z['tagR'] or z['same'] and (z['both'] or z['opposite']):
   keytips.append(dict(z,seq1=a['sequence'],seq2=b['sequence']))
 sums=[]
 for (panel,same),group in stratify(ss,['panel','same']).items():
  for label,test in [('all',lambda t:True),('unseen',lambda t:not t['seen']),('four',lambda t:t['four']),('left',lambda t:t['tagL']),('right',lambda t:t['tagR'])]:
   g=[t for t in group if test(t)]
   if not g:continue
   def avg(fields,key='presence'):
    return dec(mean(mean(float(u[key]) for u in z) for z in stratify(g,fields).values()))
   sums.append(dict(cut=k,panel=panel,same=same,sample=label,n=len(g),different=len(set(t['unique'] for t in g)),by_scan=avg(['scan','scan2']),by_type=avg(['unique']),by_event=avg([]),freq_event=avg([],'frequency'),
     wins=sum(float(t['presence'])==1 for t in g),losses=sum(float(t['presence'])==0 for t in g),both=sum(t['both'] for t in g),opposite=sum(t['opposite'] for t in g)))
 return sums,keytips

def main():
 selected='34008011 34008016 177005011 177008014 47018008 136068018 180014010 86010019 100001005 148001019 162043016 94018019 24007017 196013006 196027023 66005011 143017025 145010035 145033023 145004013 145014017 145020013 92003041 135049013 150009018'.split()
 z=[];w=[];tip=[];related=[];direct=[]
 for k in (15,'book',10,20):
  sites=[dict(t,panel='reserve' if int(t['band'])==0 else 'development') for t in table(O/f'{k}-sites.tsv')]
  index={x['left']:x for x in sites}
  assert len(sites)==len(index)
  z+=score(k,sites)
  sums,sub=swaps(k,index)
  w+=sums;tip+=sub
  direct.extend(t for t in sites if t['left'] in selected)
  with gzip.open(O/f'{k}-copies.tsv.gz','rt') as f:
   for q in csv.DictReader(f,delimiter='\t'):
    if q['target'] in selected:related.append(q)
 write(O/'adjusted.tsv',z); write(O/'checks.tsv',w);write(O/'tips.tsv',tip)
 write(O/'examples.tsv',direct);write(O/'controls.tsv',related)
 used=set(t['scan'] for t in direct)
 for t in table(O/'sources.tsv'):
  if t['order'] in used:
   with open(t['local'],'rb') as f:
    assert hashlib.file_digest(f,'sha256').hexdigest()==t['sha256']
if __name__=='__main__':main()
