"""Crops plus complete opening counts with and without G75 before G3."""
from geometry import *
from collections import Counter,defaultdict
import itertools
from corpus import units,addr,seq
specs=[(27,1395,2460,2500,2940),(67,1620,200,2460,655),(67,810,445,1990,1040),(79,550,850,1640,1625),(44,1360,480,2500,880)]
for n,(s,*crop) in enumerate(specs,1):
    p=R/sources[s]['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==sources[s]['sha256']
    Image.open(p).crop(crop).save(D/f'detail-{n}.png')
table=[]
for part in ['explore','held']:
    spots=defaultdict(list)
    for r in rows(D/(part+'-ink.tsv')):
        if r['plant']=='1' and r['side']=='after' and r['mode']=='width':spots[int(r['no'])].append(r)
    count=Counter()
    for n,(s,a,j,*_) in enumerate(sites(),1):
        for r in spots[n]:
            k=int(r['num'])
            role=r['role']
            first=a[k];nxt=a[k+1] if k+1<len(a) else None
            if not first.certain:continue
            if first.base=='G3':res='G3'
            elif first.base=='G75' and nxt and nxt.base=='G3' and nxt.certain and nxt.word==first.word:res='G75+G3'
            else:res='other'
            count[role,res]+=1
    for role in ['plant','ordinary','edge']:
        table.append(dict(sample=part,role=role,initial_G3=count[role,'G3'],initial_G75_G3=count[role,'G75+G3'],other=count[role,'other']))
save('shafts.tsv',table)
