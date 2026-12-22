"""Exploratory paired-expression search on the released reading book."""
from pathlib import Path
import sys
from collections import defaultdict, Counter
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from corpus import load, ok, table, bbox, read

def blocks(rows,trial,bridge):
    # Rows may continue across a plant. Excluded words can only intervene between the two spans in bridge mode.
    out = []
    prev = None
    for r in rows:
        if prev != r.s or r.k != 'line':
            if any(out): yield out
            out = []
        prev = r.s if r.k == 'line' else None
        j = 0
        for k in range(1,len(r.m)+1):
            if trial:
                if k<len(r.m) and r.e[k-1][0]=='none':continue
            elif (j,k) not in r.groups:continue
            if ok(r,j,k) and (not trial or (j,k) in r.trial):
                out.append((r,j,k))
            elif bridge:
                out.append(None)
            else:
                if any(out): yield out
                out = []
            j=k
        assert j==len(r.m)
    if any(out): yield out

@lru_cache(None)
def cost(a,b):
    if a==b:return 0
    if len(a)==len(b):return min(2,sum(x!=y for x,y in zip(a,b)))
    if len(a)>len(b):a,b=b,a
    return 1 if len(b)==len(a)+1 and any(b[:i]+b[i+1:]==a for i in range(len(b))) else 2

def search(ws):
    # At most one edit across the endpoint comparisons implies >=1 exact.
    by_left, by_right = defaultdict(list), defaultdict(list)
    for i,x in enumerate(ws):
        if len(x)<2:continue
        for j in range(i+2,min(len(ws),i+5)):
            y = ws[j]
            if not y:break
            if () in ws[i:j]:break
            if len(y)<2 or x==y:continue
            for rev,a,b in [(True,y,x),(False,x,y)]:
                for h,k in sorted(set(by_left[a]).union(by_right[b])):
                    if k>=i:continue
                    dist=cost(ws[h],a)+cost(ws[k],b)
                    if dist>1:continue
                    common = (set(ws[h+1:k]) & set(ws[i+1:j])) - {x,y,ws[h],ws[k]}
                    # The source puts eius before cum in clause one, then totidem vs tot.
                    literal = (k-h==4 and j-i==3 and ws[h+2]==ws[i+1]
                               and ws[h+2] in common and ws[k-1]!=ws[j-1])
                    joined=(k-h==4 and j-i==4 and ws[h+2]==ws[i+1]
                            and ws[h+2] in common and ws[k-1]!=ws[j-2]+ws[j-1])
                    short=literal and ws[k-1][:len(ws[j-1])]==ws[j-1]
                    yield h,k,i,j,rev,dist,bool(common),literal,short,joined
            by_left[x].append((i,j))
            by_right[y].append((i,j))

def location(t):
    r,j,k=t
    m=r.m[j:k]
    return f'{r.n}/{m[0][0]}.{m[0][3]}-{m[-1][0]}.{m[-1][3]}/'+','.join(map(str,bbox(m)))

def main():
    rows=load(True)
    register = {int(x['order']):x for x in read(here.parents[2]/'index.csv',',')}
    results,summary=[],[]
    for trial,bridge in [(False,False),(True,False),(False,True),(True,True)]:
        parts=list(blocks(rows,trial,bridge))
        for mode in ('strict','base'):
            method=('trial' if trial else 'group')+'-'+mode+('-bridge' if bridge else '')
            counts=Counter()
            for u,ts in enumerate(parts):
                scan=next(t[0].s for t in ts if t)
                ws=[getattr(t[0],mode)[t[1]:t[2]] if t else () for t in ts]
                for h,k,i,j,rev,dist,common,literal,short,joined in search(ws):
                    order='swap' if rev else 'same'
                    for target in ['all', 'f3r' if scan==7 else 'other']:
                        for limit in range(dist,2):
                            for category,test in [('pair',True),('link',common),('source',literal),('prefix',short),('merge',joined)]:
                                if test:counts[target,limit,order,category]+=1
                    if (scan==7 and not dist and rev) or literal:
                        results.append(dict(method=method,scan=scan,folio=register[scan]['yale_label'],
                            block=u,order=order,edits=dist,link=int(common),source=int(literal),prefix=int(short),merge=int(joined),
                            intervening=i-k-1,left=' '.join(map(location,ts[h:k+1])),
                            right=' '.join(map(location,ts[i:j+1]))))
            for target in ('f3r','all'):
                for limit in range(2):
                    data=dict(method=method,sample=target,max_edits=limit,
                              words=sum(1 for b in parts for t in b if t and (target=='all' or t[0].s==7)))
                    for order in ('swap','same'):
                        for category in ('pair','link','source','prefix','merge'):
                            data[order+'_'+category]=counts[target,limit,order,category]
                    summary.append(data)
    table(here/'summary.tsv',summary)
    table(here/'hits.tsv',results)
if __name__=='__main__':main()
