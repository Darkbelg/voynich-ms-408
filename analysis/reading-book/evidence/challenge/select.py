"""Fresh targeted sample, including unchanged close/wide and overhang sites."""
from ..model import *
from ..decisions import assign
from ..decisions import classify
from random import Random
folder=HERE/'challenge'
def choose():
    ps=book()
    rs=assign(ps)
    models=dict(fits(rs,range(1,7)))
    rng=Random(408)
    allcases=[]
    for scan in [83,115,143,188]:
        groups=defaultdict(list)
        for row in rs[scan]:
            if row.kind!='line' or row.bad:continue
            for a,b,role,l,r in row.contexts():
                if role!='line' or not (a.codes and b.codes):continue
                dec,grade,_=ps[scan-1]['evidence'][a.idx]
                orig=classify(row,models[fold(scan)],a,b,role,l,r,revised=False)[:2]
                key=('restored' if tuple(orig)!=(dec,grade) else
                    'withheld' if a.reason in ('clear','possible') and dec=='none' else
                    'added' if not a.reason and dec=='space' else
                    'control' if grade in ('strong','joined') else '')
                if key:
                    groups[key].append(dict(scan=scan,row=row.n,left=a.ink,right=b.ink,
                       x=(a.box[2]+b.box[0])//2,y=(a.box[3]+a.box[1]+b.box[3]+b.box[1])//4,kind=key))
        candidates=[]
        for k,lim in [('restored',5),('added',6),('withheld',6),('control',5)]:
            candidates+=rng.sample(groups[k],min(lim,len(groups[k])))
        candidates.sort(key=lambda t:(t['row'],t['x']))
        print(scan,Counter(t['kind'] for t in candidates))
        write(folder/f'{scan}.tsv',[{k:v for k,v in c.items() if k!='kind'} for c in candidates])
        allcases+=candidates
    write(folder/'selection.tsv',allcases)
if __name__=='__main__':choose()
