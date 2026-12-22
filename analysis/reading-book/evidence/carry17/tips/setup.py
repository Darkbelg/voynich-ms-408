from ..base import *
import re
O=OUT/'tips'
ps=edition()
idx={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
pages=defaultdict(list)
for t in table(OUT/'book-groups.tsv'):
    if re.fullmatch(r'(?:G1 )?(?:G87 )?G3[aub]? G296 G64 G75',t['word']) and not t['word'].startswith('G1 G3'):
        pages[int(t['scan'])].append(t)
a=[]
for s,z in sorted(pages.items()):
    tri=sum(t['length']=='6' for t in z)
    if len(z)<20 or min(tri,len(z)-tri)<3:continue
    for j,t in enumerate(z):
        name='set'+str(s)+'_'+str(j//23+1)
        tip=int(t['inks'].split()[-4])
        r,i=idx[tip]
        u=r.sites[i:i+4]
        a.append(dict(t,tip=tip,area=name+'x'+str(j+1),batch=name,rectangle=box(u),photo=str(ROOT/ps[s-1]['source'])))
write(O/'index.tsv',a)
for name,g in groupby(a,key=lambda t:t['batch']):
    (O/name).mkdir(exist_ok=True)
    records=[{k:t[k] for k in ['area','photo','rectangle']} for t in g]
    write(O/name/'areas.tsv',records)
    print(name,len(records))
