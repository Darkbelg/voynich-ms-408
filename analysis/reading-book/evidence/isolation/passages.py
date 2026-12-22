from ..model import rows, HERE, write
from evidence.arms.prepare import base as archived
DIR=HERE/'isolation'
def packets(selections):
    pages=archived()
    rs=rows(pages)
    for name,ranges in selections.items():
        dest=DIR/name
        dest.mkdir(exist_ok=True)
        packet=[]
        for scan,n,first,last in ranges:
            row=next(r for r in rs[scan] if r.n==n and (not first or any(t.ink==first for t in r.sites)))
            z=row.sites
            lo=next(i for i,t in enumerate(z) if t.ink==first) if first else 0
            hi=next(i+1 for i,t in enumerate(z) if t.ink==last) if last else len(z)
            assert hi>lo
            for t in z[lo:hi]:
                packet.append(dict(file=pages[scan-1]['source'],ink=t.ink,box=' '.join(map(str,t.box))))
        assert len({p['ink'] for p in packet})==len(packet)
        write(dest/'locations.tsv',packet)
if __name__=='__main__':
    packets(dict(diagrams=[(123,57,None,None),(129,28,None,None)],
                 radial=[(121,56,None,None),(121,61,None,None)],
                 earlytext=[(119,21,119021011,119021017),(146,42,146042018,146042028)],
                 latetext=[(176,10,176030013,176030020),(192,39,192039002,192039011)],
                 earlyline=[(149,23,149022013,149022024)],
                 lateline=[(162,38,162040049,162040060)]))
