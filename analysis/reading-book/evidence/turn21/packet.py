from .base import *
ps=edition()
pos={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
areas=[]
def packet(name,pairs):
    folder=OUT/name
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
def turns(*inks):
    pairs=[]
    for i in inks:
        r,j=pos[i]
        assert j==len(r.sites)-1
        pairs.extend([(r.sites[max(0,j-7)].ink,i),(r.next.sites[0].ink,r.next.sites[min(7,len(r.next.sites)-1)].ink)])
    return pairs
packet('alder',turns(183041054,183042019,183043049,183044025))
packet('beech',turns(189005052,189006057,189007034,189037042))
packet('cedar',[(188007004,188007016),(188007016,188007028),(188010015,188010028),(192011005,192011018),(192012017,192012030)])
packet('fir',[(194040006,194040023),(194042043,194042058),(194043001,194043009),(188007006,188007026),(188010016,188010027)])
packet('ash',turns(120004040)+[(137021033,137021040),(151015020,151015027),(201020008,201020015),(204003040,204003047),(67015006,67015012)])
packet("elm",[(191026017,191026030),(205020009,205020020),(205022008,205022019),(205023008,205023019),(194042043,194042058)])
packet('maple',[(120004016,120004023),(120004031,120004040),(120005001,120005010),(120005014,120005023),(68001028,68001038),(145016040,145016050),(188030015,188030025)])
packet('pine',turns(201015059,146015040,142014036)+[(162026006,162026014),(151104001,151104008),(62006013,62006021),(202026004,202026012),(185010005,185010013)])
write(OUT/'areas.tsv',areas)
# Keep the six exploratory comparisons out of the test.
from random import Random
pool=[]
for t in table(HERE/'echo21/middle.tsv'):
    r,i=pos[int(t['start'])]
    if t['sameLeft']==t['sameRight']=='1':continue
    u=r.sites[i:i+7]
    if full(u[-1]) not in ('G2','G87'):continue
    nxt=r.sites[i+7:i+8]
    pool.append((u[0].ink,(nxt[0] if nxt and nxt[0].seg==u[-1].seg else u[-1]).ink))
assert len(pool)==51
Random(2199).shuffle(pool)
for j,tag in enumerate(['reed','lime','larch','oak','yew','pear']):packet(tag,pool[j::6])
write(OUT/'areas.tsv',areas)
