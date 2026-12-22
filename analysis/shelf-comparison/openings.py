"""Adjacency and page-specific repeats in the current inventory exported by the reading book."""
import csv,json, numpy as np
from collections import Counter,defaultdict
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(p,h,rows):
 with open(D/p,'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
stars={(int(x['scan']),int(x['next_row'])):int(x['star_next']) for x in read(A/'sentences/endings.tsv')}
pages=json.loads((A/'reading-book/readings.js').read_text().split('=',1)[1].strip().rstrip(';'))['pages']
rows={(p['scan'],n):[m for r in runs for m in r[5]] for p in pages for n,k,runs in p['lines'] if k=='line'}
def match(m,j,n,mode):
 if len(m)<j+n or any(a[1]=='?' or a[4] for a in m[j:j+n]):return None
 return tuple(a[1] if mode=='group' else a[2] or a[1] for a in m[j:j+n])
def samples(m,mode,skip,n):
 return {w:i for i in reversed(range(min(16,len(m)-4)) if skip=='any' else [skip]) if (w:=match(m,i,n,mode))}
def box(ms):return ','.join(map(str,[fn(a[5][i] for a in ms) for i,fn in enumerate((min,min,max,max))]))
def place(m,j,n):return [j,m[j][0],m[j][3],m[j+n-1][0],m[j+n-1][3],box(m[j:j+n])]
def main():
 rng=np.random.default_rng(20261222); rep=9999
 pairs=[];hits=[];summary=[];listing=[]
 for group in [1,0]:
  blocks=defaultdict(list)
  for s,r in sorted(rows):
   if 183<=s<=205 and r!=1 and stars.get((s,r))==group:
    m=rows[s,r];blocks[s].append(r);listing.append([s,r,group,m[0][0],len(m),box(m[:20])])
  print('star',group,sum(map(len,blocks.values())),len(blocks))
  perm={s:np.vstack([np.arange(len(rs)),rng.permuted(np.tile(np.arange(len(rs)),(rep,1)),axis=1)]) for s,rs in blocks.items()}
  for mode in ('variant','group'):
   for skip,n in [(j,n) for j in (0,1) for n in range(1,6)]+[('any',5)]:
    score=np.zeros(rep+1,int);total=np.zeros(rep+1,int)
    for s,rs in blocks.items():
     a=[samples(rows[s,r],mode,skip,n) for r in rs]
     p=perm[s]
     ok=np.array([bool(v) for v in a]); shared=np.array([[bool(x.keys()&y.keys()) for x in a] for y in a])
     valid=np.array([all((s,k) in stars for k in range(i+1,j)) for i,j in zip(rs,rs[1:])],dtype=bool)
     earned=(shared[p[:,:-1],p[:,1:]]&valid).sum(axis=1); eligible=(ok[p[:,:-1]]&ok[p[:,1:]]&valid).sum(axis=1)
     score+=earned;total+=eligible
     pairs.append([group,mode,skip,n,s,len(rs),eligible[0],earned[0],round(earned[1:].mean(),3)])
     for r,t,x,y,v in zip(rs,rs[1:],a,a[1:],valid):
      if not v:continue
      for seq in sorted(x.keys()&y.keys()):
       hits.append([group,mode,skip,n,s,r,t,*place(rows[s,r],x[seq],n),*place(rows[s,t],y[seq],n)])
    freq=score/total
    summary.append([group,mode,skip,n,total[0],score[0],round(score[1:].mean(),3),round(freq[0],5),round(freq[1:].mean(),5),round((freq>=freq[0]-1e-12).sum()/len(freq),4)])
 table('adjacency.tsv','star detail skip length eligible matching mean_matches rate mean_rate tail',summary)
 table('by-page.tsv','star detail skip length scan lines eligible matching mean_matches',pairs)
 table('matches.tsv','star detail skip length scan row1 row2 offset1 first1 part1 last1 endpart1 box1 offset2 first2 part2 last2 endpart2 box2',hits)
 table('row-sample.tsv','scan row star first length first20box',listing)
 print('unannotated',[(s,r) for s,r in rows if 183<=s<=205 and r!=1 and (s,r) not in stars])
if __name__=='__main__':main()
