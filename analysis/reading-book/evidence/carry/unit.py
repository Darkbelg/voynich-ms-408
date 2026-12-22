"""Descriptive follow-up on the seven internal locations of the f80v match."""
from .previous import pages
from ..model import rows,PARTS,RESERVE,write,HERE
from collections import Counter
ROOT=HERE/'carry'
def count():
    ps=pages()
    rr=rows(ps)
    def span(s,n,start):
        r=next(r for r in rr[s] if r.n==n)
        i=next(i for i,t in enumerate(r.sites) if t.ink==start)
        return tuple(t.codes for t in r.sites[i:i+7])
    key=span(146,33,146033001)
    assert key==span(140,35,140035028)==span(152,7,152007040)
    records=[]
    for s,rs in rr.items():
        if s in PARTS|{129,130}:continue
        for r in rs:
            if r.bad or r.kind!='line':continue
            for i,t in enumerate(r.sites):
                run=r.sites[i:i+7]
                if tuple(z.codes for z in run)!=key or t.seg!=run[-1].seg: continue
                prev=r.sites[i-1] if i and r.sites[i-1].seg==t.seg else None
                nxt=r.sites[i+7] if i+7<len(r.sites) and r.sites[i+7].seg==t.seg else None
                interior=max(v.box[0]-u.box[2] for u,v in zip(run,run[1:]))
                a=t.box[0]-prev.box[2] if prev else None
                b=nxt.box[0]-run[-1].box[2] if nxt else None
                records.append(dict(scan=s,row=r.n,first=t.ink,last=run[-1].ink,left=a,right=b,inside=interior,
                    preceding=prev.last if prev else '',following=nxt.first if nxt else '',reserve=int(s in RESERVE),
                    left_box=' '.join(map(str,t.box)),right_box=' '.join(map(str,run[-1].box)),
                    local=str(HERE.parents[2]/ps[s-1]['source']),yale=ps[s-1]['yale']))
    write(ROOT/'unit.tsv',records)
    for k in [0,1]:
        subset=[t for t in records if t['reserve']==k and t['scan'] not in {140,146,152}]
        two=[t for t in subset if t['left']!=None and t['right']!=None]
        print(k,len(subset),len(two),len({t['scan'] for t in two}),Counter((t['left']>=20,t['right']>=20) for t in two),sum(t['inside']>=20 for t in two))
        print(Counter(t['preceding'] for t in two),Counter(t['following'] for t in two))
        both=sum(min(t['left'],t['right'])>t['inside'] for t in two)
        print(both,'with both flanks greater than every internal interval')
        assert (len(subset),len(two),both)==[(316,269,263),(25,22,21)][k]

def make_packets():
    ps=pages()
    import csv
    rr=rows(ps)
    groups={'earlier':[],'later':[]}
    with (ROOT/'unit.tsv').open() as f:
        for t in csv.DictReader(f,delimiter='\t'):
            s=int(t['scan'])
            if s in (140,146,152) or not t['left'] or not t['right']:continue
            if min(int(t['left']),int(t['right']))>int(t['inside']):continue
            r=next(r for r in rr[s] if r.n==int(t['row']))
            i=next(i for i,a in enumerate(r.sites) if a.ink==int(t['last']))
            for a in r.sites[i-2:i+3]:
                groups['earlier' if s<159 else 'later'].append(dict(file=ps[s-1]['source'],ink=a.ink,box=' '.join(map(str,a.box))))
    for group,entries in groups.items():
        path=ROOT/group
        path.mkdir(exist_ok=True)
        write(path/'locations.tsv',entries)

if __name__=='__main__':
    count()
    make_packets()
