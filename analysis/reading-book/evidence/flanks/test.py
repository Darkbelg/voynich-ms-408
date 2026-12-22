"""Identify the original pairing after matching all internal triples."""
from ..distances.find import valid,book,gap,write,HERE,table,full,seq
from ..model import fold
from collections import Counter,defaultdict
from itertools import combinations
from statistics import mean
OUT=HERE/'flanks'
EXTRA={12,15,18,55,58,64,72,87,101,124}
def split(s):
    return -1 if s in EXTRA else fold(s)
def name(f):
    return 'extra' if f==-1 else 'reserve' if f==0 else 'development'
def windows(ps,k=2):
    for group,s,p,r in valid(ps):
        ls=r.sites
        for i in range(len(ls)-k-1):
            chunk=ls[i:i+k+2]
            if chunk[0].seg!=chunk[-1].seg or not all(a.codes for a in chunk):continue
            ds=[gap(a,b) for a,b in zip(chunk,chunk[1:])]
            if min(ds)<-25 or max(ds)>150:continue
            interior=bool(r.n>1 and i and i+len(chunk)<len(ls) and ls[i-1].seg==ls[i+len(chunk)].seg)
            marks=[p['evidence'][a.idx][:2] for a in chunk[:-1]]
            trial=''.join('?' if g=='open' else 'W' if d=='space' else 'N' for d,g in marks)
            old=''.join('W' if a.reason in ('clear','possible') else 'N' for a in chunk[:-1])
            yield (s,r.n,chunk[0].ink,chunk[-1].ink,tuple(seq(a) for a in chunk),tuple(full(a) for a in chunk),tuple(ds),trial,old,interior)
def collect(win,rule):
    total=Counter()
    byfold=Counter()
    tests=defaultdict(list)
    for s,r,start,end,pooled,tags,ds,trial,old,interior in win:
        f=split(s)
        if rule=='strict' and any(6<d<20 for d in ds):continue
        if rule=='trial' and '?' in trial:continue
        if rule=='inside' and not interior:continue
        sig=trial if rule=='trial' else old if rule=='index' else ''.join('W' if d>=20 else 'N' for d in ds)
        t=tags if rule=='tags' else pooled
        key=(sig,' '.join(t[1:-1]))
        left,right=t[0],t[-1]
        if f>0:
            total[key,left,right]+=1
            byfold[f,key,left,right]+=1
        tests[s,key].append((r,start,end,left,right))
    for (s,key),q in tests.items():
        f=split(s)
        def n(l,r):return total[key,l,r]-byfold[f,key,l,r]
        for (r,i,j,a,b),(rr,u,v,c,d) in combinations(q,2):
            if r==rr or a==c or b==d:continue
            x,y,z,w=n(a,b),n(c,d),n(a,d),n(c,b)
            actual=(2*x+1)*(2*y+1)
            other=(2*z+1)*(2*w+1)
            yield (name(f),s,key[0],key[1],int(not {a,c}&{b,d}),1 if actual>other else 0 if actual<other else .5,r,i,j,a,b,rr,u,v,c,d,x,y,z,w)
def detail(t):
    return dict(zip('sample scan pattern middle distinct win row1 first1 last1 left1 right1 row2 first2 last2 left2 right2 observed1 observed2 swapped1 swapped2'.split(),t))
def score(pairs,rule):
    z=defaultdict(lambda:defaultdict(Counter))
    extra=[]
    for t in pairs:
        sample,s,sig,mid,distinct,win=t[:6]
        if sample=='extra' and rule in ('primary','five'):extra.append(detail(t))
        for d in range(distinct+1):
            z[sample,sig,d][s][win]+=1
    if extra:write(OUT/('extra-'+rule+'.tsv'),extra)
    for (sample,sig,d),scans in sorted(z.items()):
        vals=[(ct[1]+.5*ct[.5])/ct.total() for ct in scans.values()]
        total=sum(scans.values(),Counter())
        yield dict(rule=rule,sample=sample,pattern=sig,distinct=d,scans=len(vals),pairs=total.total(),win=total[1],tie=total[.5],loss=total[0],rate=round(mean(vals),8))
def main():
    from ..carry.previous import pages
    ps=pages("edition10")
    results=[]
    for k in (2,3):
        wins=list(windows(ps,k))
        print(k,len(wins),flush=True)
        for rule in (['primary','inside','strict','trial','index','tags'] if k==2 else ['five']):
            results.extend(score(collect(wins,rule),rule))
    write(OUT/'results.tsv',results)
    check={(a['sample'],a['widths']):a for a in table(OUT/'recount/results.tsv') if int(a['pairs'])}
    for t in results:
        if t['rule']=='primary' and t['distinct']==0:
            b=check.pop((t['sample'],t['pattern']))
            assert all(int(b[k])==t[k] for k in ('scans','pairs','win','loss','tie')) and float(b['scan_mean'])==t['rate']
    assert not check
if __name__=='__main__':main()

