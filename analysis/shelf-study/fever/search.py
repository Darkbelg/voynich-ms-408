"""Look for paired conditions in the visual book, preserving reading-book locations."""
from pathlib import Path
import sys
import random
from collections import defaultdict, Counter
from itertools import product
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as c

def stream(rows, mode="base"):
    # Tokens are recorded groups. Uncertain/unknown words retain their positions.
    ids={():0}
    inverse={0:()}
    blocks=[]
    last=None
    for r in rows:
        if r.k!='line':continue
        if not last or last.s!=r.s or r.star or last.n+1!=r.n:
            blocks.append((r.s,[],[]))
        last=r
        _,seq,loc=blocks[-1]
        for i,j in r.groups:
            x=(r.strict if mode=='strict' else r.base)[i:j]
            if not c.ok(r,i,j) or (mode=='trial' and (i,j) not in r.trial):x=()
            v=ids.setdefault(x,len(ids))
            inverse[v]=x
            seq.append(v)
            loc.append((r,i,j))
    return blocks,inverse

def matches(seq, size):
    # Repeated condition F. Intervening N near second F. Vehicle pair A, V.
    # Three attested orders F A N F V, A F V N F, A F N F V
    for i,f in enumerate(seq):
        if size[f]<2:continue
        for j in range(i+3,min(len(seq),i+9)):
            if seq[j]!=f:continue
            for n in (j-1,j-2):
                neg=seq[n]
                if not neg or neg==f or neg in seq[max(0,i-2):i]:continue
                for a in range(max(0,i-5),min(i+4,n)):
                    w=seq[a]
                    if size[w]<2 or w==f or w==neg:continue
                    for v in range(max(i+1,j-5) if a<i else j+1,min(len(seq),j+6)):
                        if n<=v<=j:continue
                        wine=seq[v]
                        if size[wine]<2 or wine in (w,f,neg):continue
                        # Require each vehicle only once inside the two clauses
                        lo=min(a,i);hi=max(v,j)+1
                        if seq[lo:hi].count(w)>1 or seq[lo:hi].count(wine)>1 or seq[lo:hi].count(f)>2:continue
                        frame=1 if i<a else 2 if v<j else 3
                        parallel=(frame==1 and a-i==v-j and a-i>1 and seq[a-1]==seq[v-1] and seq[a-1]) or (frame!=1 and n>i+1 and i>0 and seq[i-1]==seq[n-1] and seq[i-1])
                        yield (f,neg,w,wine),(i,j,n,a,v),frame,bool(parallel)

def scan(blocks,inverse):
    size=[len(inverse[i]) for i in range(len(inverse))]
    allhits=defaultdict(list)
    for b,(s,seq,loc) in enumerate(blocks):
        for key,pos,frame,parallel in matches(seq,size):
            allhits[key].append((s,b,pos,frame,parallel))
    return allhits
def ns(h):return len({a[0] for a in h})
def show(hits,inverse):
    print(len(hits),sum(map(len,hits.values())),Counter(ns(h) for h in hits.values()))
    print("parallel",sum(a[4] for h in hits.values() for a in h),sum(ns(h)>1 and any(a[4] for a in h) for h in hits.values()))
    for key,h in sorted(hits.items(),key=lambda x:-ns(x[1]))[:12]:
        print(*(inverse[k] for k in key),h[:5])
if __name__=="__main__":
    rows=c.load()
    blocks,inverse=stream(rows)
    hits=scan(blocks,inverse)
    show(hits,inverse)
