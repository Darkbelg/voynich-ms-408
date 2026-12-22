"""Matched two, three, four cups and descending controls."""
from .select import *
def main():
    ps=book()
    rs=rows(ps)
    summary=[]
    for group,targets in [('rose',[119002015,153003006,148007018,39012028]),('bay',[200013041,172010014,201002050,196003030])]:
        folder=OUT/group
        folder.mkdir(exist_ok=True)
        packet=[]
        for k in targets:
            s=k//1000000
            p=ps[s-1]
            r,i=next((r,i) for r in rs[s] for i,t in enumerate(r.sites) if t.ink==k)
            x=r.sites[max(0,i-5):i+5]
            edge=i==len(r.sites)-1
            if edge:x.extend(r.next.sites[:5])
            assert len(x)>=8
            packet.extend(dict(file=p['source'],ink=t.ink,box=' '.join(map(str,t.box))) for t in x)
            summary.append(dict(batch=group,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=k,pair='',type='end' if edge else 'inside',gap='',first=x[0].ink,last=x[-1].ink,local=str(ROOT/p['source']),yale=p['yale']))
        write(folder/'locations.tsv',packet)
    write(OUT/'controls.tsv',summary)
if __name__=='__main__':main()
