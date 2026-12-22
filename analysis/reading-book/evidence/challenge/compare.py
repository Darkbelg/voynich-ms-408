from ..model import *
from ..decisions import assign
folder=HERE/'challenge'
groups=defaultdict(Counter)
out=[]
ps=book()
rs=assign(ps)
index={(r.s,a.ink):ps[r.s-1]['evidence'][a.idx][:2] for rr in rs.values() for r in rr for a in r.sites}
def key(r):
    return tuple(int(r[k]) for k in ['scan','row','left','right'])
readers=[{key(t):t for file in names for t in table(folder/(file+'.tsv'))}
         for names in [('stone','fir'),('lake','cedarwood')]]
for t in table(folder/'selection.tsv'):
    l,r=[d.pop(key(t)) for d in readers]
    s,n,i,j=key(t)
    dec,grade=index[s,i]
    groups[t['kind'],grade][l['gap'],r['gap']]+=1
    out.append(dict(t,decision=dec,grade=grade,a=l['gap'],b=r['gap'],a_px=l['px'],b_px=r['px']))
assert not any(readers)
write(folder/'agreement.tsv',out)
for k,v in sorted(groups.items()):print(k,v)
