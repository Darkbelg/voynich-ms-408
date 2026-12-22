from .base import *
from random import Random
def blocks(x):
    for missing,seq in groupby(range(len(x)),key=lambda i:x[i]=='?'):
        if not missing:continue
        seq=list(seq)
        a,b=seq[0],seq[-1]+1
        L=max([0]+[k for k in range(4,8) if x[:a][-k:]==TARGET[-k:]])
        R=max([0]+[k for k in range(4,8) if x[b:b+k]==TARGET[:k]])
        if L or R:yield a,b,L,R
def main():
    ps=edition()
    d=defaultdict(list)
    guide={int(t['ink']) for f in ('dictionary/10-review/visual/reader-guide','parallel/review/late-guide') for t in table(ROOT/'analysis'/f/'examples.tsv')}
    keep=[]
    q={int(t['ink']):t for t in table(ROOT/'analysis/parallel/review/queue.tsv')}
    for s,r,u,x in fragments(ps):
        for a,b,L,R in blocks(x):
            d[s].append((r,u,x,a,b))
            keep.append(dict(scan=s,row=r.n,first=u[a].ink,last=u[b-1].ink,before=L,after=R,inner=' '.join(str(t.ink) for t in u[a:b]),box=box(u[a:b]),left=' '.join(x[:a][-9:]),right=' '.join(x[b:b+9])))
    write(OUT/'blocks.tsv',keep)
    allrows=[]
    for s,groups in d.items():
        rnd=Random(408+s)
        p=ps[s-1]
        run={m[0]:w for n,k,rr in p['lines'] for w,*_,ms in rr for m in ms}
        seen=set()
        for r,u,x,a,b in groups:
            loc=u[a:b]
            for t in loc: assert t.ink in q,t.ink
            candidates=[t for j,t in enumerate(u) if (a-5<=j<b+5 or run[t.ink] in (run[u[a].ink],run[u[b-1].ink])) and t.codes and t.ink not in seen|guide]
            rnd.shuffle(candidates)
            controls=sorted(candidates,key=lambda t:run[t.ink] not in (run[u[a].ink],run[u[b-1].ink]))[:2]
            for t in loc+controls:
                assert t.ink not in seen|guide
                seen.add(t.ink)
                allrows.append(dict(scan=s,folio=p['label'],row=r.n,ink=t.ink,run=run[t.ink],block=u[a].ink,key=full(t),kind='control' if t in controls else 'target',photo=str(ROOT/p['source']),rectangle=box([t])))
    write(OUT/'private.tsv',allrows)
    for name,l,h in [('willow',0,80),('rowan',81,125),('hazel',126,159),('birch',160,206)]:
        path=OUT/name
        path.mkdir(exist_ok=True)
        a=[{k:t[k] for k in ('ink','photo','rectangle')} for t in allrows if l<=t['scan']<=h]
        Random(2200+l).shuffle(a)
        write(path/'locations.tsv',a)
        print(name,len(a))
if __name__=='__main__':main()
