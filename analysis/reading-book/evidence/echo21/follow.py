"""Recheck the f105v selection elsewhere in the reading book."""
from check import OUT, HERE, gap, key, box, rows, load, write, pairwise
from evidence.model import PARTS

def details(pg, r, u):
    return dict(scan=pg['scan'],folio=pg['label'],row=r.n,
                start=u[0].ink,end=u[-1].ink,box=box(u),
                gaps=' '.join(str(gap(b,c)) for b,c in pairwise(u)),
                decisions=' '.join('/'.join(pg['evidence'][b.idx][:2]) for b in u[:-1]),
                local=str(HERE.parents[2]/pg['source']),yale=pg['yale'])

def main():
    p,a,E=load()
    first=key(a[188,7][5:15])
    assert len(first)==10
    long=[]
    central=[]
    for s,rr in rows(p).items():
        if s in PARTS|{129,130}:
            continue
        pg=p[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in pg.get('detachedRows',[]):
                continue
            for i in range(len(r.sites)-4):
                z=r.sites[i:i+10]
                if key(z[:8])==first[:8]:
                    long.append(dict(**details(pg,r,z),same9=int(key(z[:9])==first[:9]),same10=int(key(z)==first)))
                if not i or len(z)<6 or key(z[:5])!=first[3:8]:
                    continue
                u=r.sites[i-1:i+6]
                if not key(u):
                    continue
                central.append(dict(**details(pg,r,u),before=gap(u[0],u[1]),after=gap(u[-2],u[-1]),
                                    inside=max(gap(b,c) for b,c in pairwise(u[1:-1])),
                                    sameLeft=int(key(u)[0]==first[2]),sameRight=int(key(u)[-1]==first[8])))
    write(OUT/'copies.tsv',long)
    write(OUT/'middle.tsv',central)
    assert len(long)==4 and all(z['same9'] for z in long)

if __name__=='__main__':main()
