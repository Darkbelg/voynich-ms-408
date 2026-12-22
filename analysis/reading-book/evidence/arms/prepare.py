"""Flag-order review. Do not select by existing tip tags or proposed dots."""
from ..model import book,HERE,table,rows,write
from collections import defaultdict, Counter
from random import Random
from pathlib import Path
import gzip,json
DIR=HERE/'arms'

def base():
    with gzip.open(DIR/'before.js.gz','rt') as f:
        return json.loads(f.read().split('=',1)[1].rstrip(';\n'))['pages']

def main():
    pages=base()
    candidates=defaultdict(list)
    ctr=defaultdict(list)
    rng=Random(408)
    for scan,rr in rows(pages).items():
        p=pages[scan-1]
        for r in rr:
            if r.kind!='line':continue
            for x,y in zip(r.sites,r.sites[1:]):
                if x.reason or x.seg!=y.seg or {x.codes,y.codes}!={(7,),(87,)}: continue
                high,low=(x,y) if x.codes==(7,) else (y,x)
                a,b=rng.sample([x,y],2)
                record=dict(file=p['source'],a=a.ink,box_a=' '.join(map(str,a.box)),
                            b=b.ink,box_b=' '.join(map(str,b.box)))
                meta=dict(scan=scan,row=r.n,first=x.ink,second=y.ink,shaft=high.ink,ring=low.ink)
                if x==high and high.box[2]>=low.box[2]:
                    candidates[scan].append((record,meta))
                else:ctr[scan].append((record,meta))
    all_pairs=[]
    excluded=set()
    for late,n in [(False,5),(True,5)]:
        keys=[s for s in candidates if (s>=159)==late]
        data=[pair for s in keys for pair in candidates[s]]
        excluded.update(v for _,m in data for v in (m['first'],m['second']))
        pool=[pair for s in keys for pair in ctr[s]]
        rng.shuffle(pool)
        controls=[]
        for r,m in pool:
            if not {m['first'],m['second']}&excluded:
                controls.append((r,m))
                excluded.update((m['first'],m['second']))
            if len(controls)>=24:break
        merged=sorted([(r,m,'check') for r,m in data]+[(r,m,'comparison') for r,m in controls],
                      key=lambda pair:(pair[1]['scan'],pair[1]['row'],pair[1]['first']))
        for i in range(n):
            name=('late' if late else 'early')+str(i)
            batch=merged[i*len(merged)//n:(i+1)*len(merged)//n]
            (DIR/name).mkdir(exist_ok=True)
            write(DIR/name/'locations.tsv',[r for r,m,k in batch])
            all_pairs.extend(dict(batch=name,role=k,**m) for r,m,k in batch)
            print(name,len(batch))
    write(DIR/'selection.tsv',all_pairs)
if __name__=='__main__':main()
