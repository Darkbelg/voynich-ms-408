"""Both half combinations require a real witness and each witnesses a separate leaf when possible."""
from .test import *
from itertools import product

def complete(k):
 rows=[t for t in table(O/f'{k}-sites.tsv') if t['actual']=='1']
 bins=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
 for t in rows:
  w=tuple(t['sequence'].split())
  m=int(t['L'])
  bins[m,len(w)-m,w[m-1:m+1]][w[:m]][w[m:]].append(t)
 out=[]
 details=[]
 for (m,n,_),g in bins.items():
  for a,b in combinations(sorted(x for x in g if len(g[x])>1),2):
   for c,d in combinations(sorted(set(g[a])&set(g[b])),2):
    four=(a[-2:]==b[-2:] and c[:2]==d[:2])
    sets=[g[i][j] for i,j in product((a,b),(c,d))]
    def distinct(sets,used=()):
     if not sets:return []
     for t in sets[0]:
      l=leaf(int(t['scan']))
      if l in used:continue
      ans=distinct(sets[1:],used+(l,))
      if ans is not None:return [t]+ans
     return None
    allw=distinct(sets)
    fresh=[[t for t in u if not t['seen']] for u in sets]
    freshw=distinct(fresh)
    choice=freshw or allw or ([u[0] for u in fresh] if all(fresh) else [u[0] for u in sets])
    tag=str(k)+'-'+str(len(out)+1)
    out.append(dict(cut=k,tag=tag,L=m,R=n,four=int(four),leaves=int(bool(allw)),unseen=int(all(fresh)),both=int(bool(freshw)),uses=text(len(z) for z in sets),
     a=text(a),b=text(b),c=text(c),d=text(d),witnesses=text(t['left'] for t in choice)))
    for i,zz in enumerate(sets):
     for t in zz:details.append(dict(tag=tag,cell=('ac','ad','bc','bd')[i],selected=int(t==choice[i]),**t))
 print(k,len(out),Counter((t['four'],t['leaves'],t['unseen'],t['both']) for t in out))
 return out,details

def main():
 allsets=[];details=[]
 for k in (15,'book',10,20):
  z,d=complete(k);allsets+=z;details+=d
 write(O/'sets.tsv',allsets)
 write(O/'witnesses.tsv',details)
 checked=set()
 for t in details:
  if t['cut']=='15' and t['selected']:checked.add(t['scan'])
 for t in table(O/'sources.tsv'):
  if t['order'] in checked:
   with open(t['local'],'rb') as f:assert __import__('hashlib').file_digest(f,'sha256').hexdigest()==t['sha256']
if __name__=='__main__':main()
