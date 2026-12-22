"""Additional checks after the two initial forecasts. Use the same row-end definitions."""
from study import *
from model import mapdata
s=get('predicted-runs.tsv')
raw=project(sorted(set(int(r['scan']) for r in s)))
ends={(int(n),int(k)):max((int(m[9]) for j in runs for m in raw.get((int(n),j),[])),default=None) for n,v in mapdata.items() for k,runs in v['rows'].items()}
out=[]
for r in s:
    if not r['row'] or float(r['rotation']): continue
    n,y=int(r['scan']),int(r['row'])
    i=r['mask'].index('_')
    m=raw[n,int(r['word'])][i]
    assert m[5]==forms[int(r['triangle'])]
    x=(int(m[7])+int(m[9]))/2
    prev=ends.get((n,y-1))
    if y>1 and prev is None:continue
    zone='top' if y==1 else 'clear' if x>=prev+60 else 'under' if x<=prev-60 else 'edge'
    out.append(dict(**r,zone=zone,above=prev,x=x))
save('predicted-rows.tsv',out)
for z in ('under','top','clear','edge'):
    print(z,Counter((r['bar'],r['triangle']) for r in out if r['zone']==z))
for keys in [('scan','mask','zone'),('scan','row','mask','zone')]:
    bins=defaultdict(lambda:[[],[]])
    for r in out:
        if r['zone']=='edge':continue
        bins[tuple(r[k] for k in keys)][int(r['bar'])].append(r)
    print(keys, Counter('higher' if any(r['triangle']=='1' for r in b) else 'tie' for a,b in bins.values() if a and b))
    if 'row' in keys:
        for a,b in bins.values():
            if a and b:print('paired',[(r['word'],r['text'],r['zone']) for r in a+b])
