"""Contiguous comparisons selected from the masked test and two independent searches."""
from ..model import book,rows,write,HERE
from random import Random
OUT=HERE/'pivot'
# target, positions before it, positions from the target
GROUPS={
'low':[(82002020,5,6),(125003006,5,6),(155006008,5,6),(155005007,5,6)],
'folio':[(139039006,5,6),(139050011,5,6),(140016016,5,6),(140003038,5,6)],
'star':[(189013032,5,6),(184005001,0,8),(194015001,0,8),(188006005,4,6)],
'long':[(191005019,3,11),(197011001,0,11),(201004041,5,6)],
'water':[(145013022,5,6),(145028022,5,6),(145001026,2,10),(157040001,0,11)],
'leaf':[(119016033,5,6),(119025023,5,6),(119014025,5,6),(120009020,5,6)],
'early':[(40005021,5,6),(40005005,4,6),(39005011,5,6),(39010012,5,6)],
'seam':[(145001001,0,7),(145110005,4,1),(139009001,0,7),(139008005,4,1),(82002001,0,7),(82001005,4,1)]}
def main():
    ps=book()
    indexed={(s,t.ink):(r,i) for s,rr in rows(ps).items() for r in rr for i,t in enumerate(r.sites)}
    items=[]
    for batch,targets in GROUPS.items():
        dest=OUT/batch
        dest.mkdir(exist_ok=True)
        data=[]
        ordered=targets.copy()
        Random(408).shuffle(ordered)
        for target,l,k in ordered:
            s=target//10**6
            p=ps[s-1]
            r,i=indexed[s,target]
            part=r.sites[max(0,i-l):i+k]
            assert len(part)==l+k,(target,len(part))
            items.append(dict(batch=batch,scan=s,folio=p['label'],row=r.n,target=target,first=part[0].ink,last=part[-1].ink,local=str(HERE.parents[2]/p['source']),yale=p['yale']))
            data.extend(dict(file=p['source'],ink=t.ink,box=' '.join(map(str,t.box))) for t in part)
        assert len({t['ink'] for t in data})==len(data)
        write(dest/'locations.tsv',data)
    write(OUT/'selection.tsv',items)
if __name__=='__main__':main()
