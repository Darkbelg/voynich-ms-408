"""Coordinates alone for three pairs of independent visual reviewers."""
from .select import O,table,write,edition,rows,full,box,ROOT
def main():
    ps=edition()
    index={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
    items=[]
    for t in table(O/'forecasts.tsv'):
        if t['form']!='?' or t['mode']!='book':continue
        r,i=index[int(t['ink'])]
        u=r.sites[i-2:i+3]
        assert len(u)==5 and len(set(a.seg for a in u))==1 and full(u[2])=='?' and box(u)==t['context']
        items.append((r,u))
    assert len(items)==27
    areas=[]
    for j,name in enumerate(('orchard','cherry','cove')):
        z=[]
        folder=O/name
        folder.mkdir(exist_ok=True)
        for k,(r,u) in enumerate(items[9*j:9*(j+1)],1):
            area=name+str(k)
            areas.append(dict(area=area,scan=r.s,row=r.n,first=u[0].ink,last=u[-1].ink,inks=' '.join(str(x.ink) for x in u)))
            z.append(dict(area=area,photo=str(ROOT/ps[r.s-1]['source']),rectangle=box(u)))
        write(folder/'areas.tsv',z)
    write(O/'areas.tsv',areas)
if __name__=='__main__':main()
