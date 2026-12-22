"""Exploratory search prompted by the two adjacent pairs on f78. No boundaries are inferred."""
from study import *
pat=re.compile('(◇▲|▲|)([△■])(◆?)(●★?✚)')
out=[]
for p in parts:
    for (n,j),rr in itertools.groupby(d[p],lambda r:(r['scan'],r['segment'])):
        rs=list(rr)
        for i,r in enumerate(rs):
            a=pat.fullmatch(r['text'])
            if not a:continue
            for z in range(i+1,len(rs)):
                s=rs[z]
                b=pat.fullmatch(s['text'])
                if b and a[1]==b[1] and a[4]==b[4] and a[3]!=b[3]:
                    out.append(dict(set=p,scan=n,folio=r['folio'],segment=j,first=r['word'],other=s['word'],lag=z-i,gap=r['after'] if z==i+1 else '',
                               left=r['text'],right=s['text'],firstBox=r['box'],secondBox=s['box'],pair=(a[2]+b[2] if a[3] else b[2]+a[2])))
save('side-by-side.tsv',out)
print('Same segment',Counter(s['pair']for s in out))
print('Consecutive',Counter(s['pair']for s in out if s['lag']==1))
for r in out:
    if r['lag']==1: print(r['folio'],r['first'],r['left'],r['gap'],r['right'],r['other'])
for label,keep in [('all',lambda r:True),('change',lambda r:r['pair']=='△■'),('same shapes as f78r',lambda r:{r['left'],r['right']}=={'◇▲△◆●★✚','◇▲■●★✚'})]:
    lengths=Counter((p,r['scan'],r['segment']) for p in parts for r in d[p])
    sel=[r for r in out if keep(r)]
    print(label,'pairs',len(sel),'adjacent',sum(r['lag']==1 for r in sel),'expected adjacent if reordered within segment',round(sum(2/lengths[r['set'],r['scan'],r['segment']] for r in sel),2))
    if label.startswith('same'):print([(r['folio'],r['first'],r['other'],r['lag']) for r in sel])
