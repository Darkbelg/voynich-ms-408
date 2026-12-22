from .base import HERE,edition,rows,table,write
from ..hidden.predict import box
from ..distances.find import ROOT
out=HERE/'slot16'
ps=edition()
pos={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
def packet(name,pairs):
    folder=out/name
    folder.mkdir(exist_ok=True)
    records=[]
    for j,(a,b) in enumerate(pairs,1):
        r,i=pos[a]
        q,h=pos[b]
        assert q is r and i<=h
        u=r.sites[i:h+1]
        areas.append(dict(area=name+str(j),scan=r.s,row=r.n,first=a,last=b,inks=' '.join(str(x.ink) for x in u)))
        records.append(dict(area=name+str(j),photo=str(ROOT/ps[r.s-1]['source']),rectangle=box(u)))
    write(folder/'areas.tsv',records)
areas=[]
src=list(table(HERE/'unused16/targets.tsv'))
for n,a,b in [('dew',0,4),('bud',4,8),('sky',8,11),('bay',11,14),('oak',14,17),('fern',17,20),('rose',20,23),('pea',23,26),('iris',26,28)]:
    packet(n,[(int(t['first']),int(t['last'])) for t in src[a:b]])
packet('vine',[(182101001,182101006),(182102001,182102006),(182010020,182010029),(182011010,182011019),(182012029,182012038),(182001029,182001036)])
packet('ash',[(201019001,201019007),(201021015,201021019),(201038001,201038006),(201040049,201040053),(201041001,201041007),(201042001,201042007)])
packet('lily',[(184014001,184014005),(184016025,184016030),(184033001,184033004),(184036017,184036022),(184037001,184037005),(184038022,184038027)])
packet('elm',[(204042008,204042021),(129030001,129030006),(187016026,187016039),(177009026,177009038)])
packet('pine',[(60010001,60010009),(61015006,61015016),(163105001,163105004),(76009009,76009018)])
packet('pinecone',[(144023001,144023010),(144027016,144027023),(144020025,144020031),(146016002,146016008),(193029022,193029028)])
packet('fig',[(142003001,142003008),(142007034,142007040),(202033001,202033007),(202035021,202035028)])
write(out/'areas.tsv',areas)
