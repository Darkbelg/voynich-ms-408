from packet import *
from census import raw
import csv
with (here/'before.tsv').open() as f:
    old={int(ink):group for r in csv.DictReader(f, delimiter='\t')
         if r['role']=='label' and len(r['ink'].split())==len(r['groups'].split())
         for ink,group in zip(r['ink'].split(),r['groups'].split())}
(here/'controls').mkdir(exist_ok=True)
ids=[164004,98003,100004,99006,11003,70006,96003,70003,100005,99004,127003,70004]
rows=[]
for i,num in enumerate(ids,1):
    ink=130000000+num
    s=num//1000
    m,=[item for r in runs[s] for item in raw[int(r['word'])] if int(item[2])==ink]
    r,=[r for r in runs[s] if m in raw[int(r['word'])]]
    l,t,w,b=map(int,m[7:11])
    x,y,a=(l+w)//2,(t+b)//2,-int(r['rotation'])
    plate=here/'controls'/f'{i:02d}.png'
    shot(plate,x,y,a,64,54)
    vips('resize',plate,plate.with_suffix('.v'),5)
    vips('copy',plate.with_suffix('.v'),plate)
    plate.with_suffix('.v').unlink()
    rows.append(f'{i:02d}\t{ink}\t{x}\t{y}\t{a}\t{old[ink]}')
(here/'controls.tsv').write_text('card\tink\tx\ty\tangle\tbook\n'+'\n'.join(rows)+'\n')
