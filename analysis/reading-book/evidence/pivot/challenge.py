"""Re-score the one reserved hit with the alternate readings and check the putative shared gap."""
from .select import OUT
from ..model import book,rows,table,write,RESERVE,PARTS
from ..preclose.test import fit,cut_windows
from collections import Counter
from itertools import product
def challenge(rs):
    # This holds out the entire original reserve. Change only the two disputed readings on f20v.
    train=[rr for s,rr in rs.items() if s not in RESERVE]
    _,_,c=fit(train)
    (left,right),= [pair for r in rs[40] for kind,pair,a,b in cut_windows(r) if a.ink==40005020]
    assert left==((54,),(2,),(57,)) and right==((7,),(5,),(87,))
    out=[]
    for b,d in product([2,5],[57,87]):
        seq=((54,),(b,),(d,))
        h,w,g=[c[k,0,seq] for k in ('end','wrap','gap')]
        ok=h>=3 and h/c['end']>2*max(w/c['wrap'],g/c['gap'])
        out.append(dict(ink18=b,ink19=d,ends=h,wraps=w,internal=g,passes=int(ok),both_at_end=c['end',(seq,right)]))
    write(OUT/'alternatives.tsv',out)
    print(out)
def anchor(rs,ps):
    sig=(3,2,296,64,75,1,87,3,296,296)
    out=[]
    def gap(a,b):
        return b.box[0]-a.box[2] if a and b and a.seg==b.seg else ''
    for s,rr in rs.items():
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.n in p.get('detachedRows',[]):continue
            for i in range(len(r.sites)-len(sig)+1):
                x=r.sites[i:i+10]
                if x[0].seg!=x[-1].seg or any(a.codes!=(b,) for a,b in zip(x,sig)):continue
                prev=r.sites[i-1] if i and r.sites[i-1].seg==x[0].seg else None
                before=r.sites[i-2] if i>=2 else None
                later=r.sites[i+10:i+12]
                after=later[0] if later and later[0].seg==x[-1].seg else None
                final=later[1] if len(later)>1 and after else None
                spans=[gap(a,b) for a,b in zip(x,x[1:])]
                out.append(dict(scan=s,row=r.n,first=x[0].ink,last=x[-1].ink,previous=prev.last if prev else '',
                                earlier=gap(before,prev),left=gap(prev,x[0]),middle=spans[4],max_other=max(spans[:4]+spans[5:]),
                                after=after.first if after else '',before_11=gap(x[-1],after),after_11=gap(after,final),
                                reserve=int(s in RESERVE),local=str(OUT.parents[3]/p['source']),yale=p['yale']))
    write(OUT/'parallel.tsv',out)
    for k in (0,1):
        ss=[r for r in out if r['reserve']==k]
        print(k,len(ss),sum(20<=r['middle']<=150 for r in ss),sum(r['max_other']>=20 for r in ss),Counter(t['previous'] for t in ss),Counter(t['after'] for t in ss))
if __name__=='__main__':
    ps=book()
    rs={s:rr for s,rr in rows(ps).items() if s not in PARTS|{129,130}}
    challenge(rs)
    anchor(rs,ps)
