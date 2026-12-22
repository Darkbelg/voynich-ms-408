from .base import HERE,edition,rows,table,write
from ..hidden.predict import box
from ..distances.find import ROOT
out=HERE/'link19'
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
packet('pine',[(12005015,12005025),(43002010,43002021),(88002019,88002028),(5001004,5001014),(94022002,94022011),(43018012,43018019)])
packet('ash',[(185004028,185004035),(185005001,185005008),(185021018,185021025),(185022001,185022008),(185023047,185023054),(185024001,185024008)])
def around(name,ids,left=3,right=3):
    ends=[]
    for ink in ids:
        r,i=pos[ink]
        ends.append((r.sites[max(0,i-left)].ink,r.sites[min(len(r.sites)-1,i+right)].ink))
    packet(name,ends)
packet('beech',[(60003001,60003009),(60004015,60004022),(111008001,111008015),(178017029,178017038),(89011004,89011012),(50003003,50003014)])
around('hazel',[166001005,73007003,143033036,142023003,78015010,124001053,84004006,32011010,142027003,124006009])
around('elm',[155033032,9003007,191040023,149002008,200026023,119008027,44013012,71003009,183016007,82003025])
ch=[int(t['ink']) for t in table(out/'holes.tsv') if t['direction']=='forward' and t['mask']=='1' and t['book']=='whole' and t['guess2']!=t['guess4']]
assert len(ch)==16
around('reed',ch[:8],5,2)
around('lily',ch[8:],5,2)
around('cedar',[8005011,75001005,162009036,162020006,162039012,163011018],3,4)
chosen=list(table(out/'selected.tsv'))
for batch,start in zip(['fir','oak','bay'],range(3)):
    around(batch,[int(t['ink']) for t in chosen[start::3]],3,3)
packet('sun',[(136026001,136026005),(149103001,149103004),(123022001,123022004),(124006006,124006017),(78015001,78015012),(84004001,84004008)])
packet('iris',[(73006001,73006009),(73007001,73007011),(73009001,73009009),(73010001,73010009),(60004013,60004022),(88002016,88002030),(111008003,111008013)])
around('cove',[91006040,91007023,91008026,91010005,91011042,91012016,92002046,92003029,92005042,92010006],3,4)
around('lake',[30005005,30007013,30011011,145014007,145018026,145022011,145024006,145026007,145033012,145039014],3,3)
write(out/'areas.tsv',areas)
