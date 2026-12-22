from .base import HERE,edition,rows,table,write
from ..hidden.predict import box
from ..distances.find import ROOT
out=HERE/'link20'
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
    if name=="ford":records[4]["rectangle"]="335 375 925 600"
    write(folder/'areas.tsv',records)
areas=[]
def around(name,ids,left=3,right=3):
    ends=[]
    for ink in ids:
        r,i=pos[ink]
        ends.append((r.sites[max(0,i-left)].ink,r.sites[min(len(r.sites)-1,i+right)].ink))
    packet(name,ends)
packet('river',[(196047006,196047017),(145026001,145026013),(183050013,183050025),(183029009,183029026),(190038008,190038024)])
packet('hill',[(131143001,131143005),(128025001,128025008),(121061001,121061008),(162309001,162309004),(162310001,162310005),(132015007,132015013),(114009004,114009008),(157066012,157066018),(157067011,157067017)])
packet('fen',[(137014034,137014047),(199036009,199036014),(199037001,199037006),(142016015,142016026),(146021027,146021032),(146022001,146022006),(197011001,197011006),(184026024,184026029),(191041020,191041025),(137015001,137015006)])
packet('ford',[(171002008,171002015),(198038006,198038012),(133001004,133001008),(200010050,200010055),(111001001,111001012),(14002016,14002020)])
packet('vale',[(169002018,169002029),(205021028,205021039),(191033030,191033035),(197005001,197005006),(192043034,192043041),(150025001,150025010),(205028001,205028010)])
packet('bank',[(125002001,125002008),(155015007,155015014),(193015004,193015016),(185044008,185044023),(183050013,183050025)])
around('pier',[80018012,27015004,192005038,169002023,205021033,197005005,191033033],5,6)
from .select import main as select
for name,ids in zip(('port','sea','cliff','shore'),select().values(),strict=True):around(name,ids,3,3)
packet('tide',[(130210001,130210009),(132001001,132001009),(130039001,130039006),(133021001,133021006),(133018004,133018009),(132015005,132015013),(133001001,133001009)])
packet('sand',[(95007026,95007034),(150013040,150013047),(189032033,189032040),(190013018,190013026),(198038004,198038014),(14002013,14002022),(111001006,111001013),(200010047,200010055)])
write(out/'areas.tsv',areas)
