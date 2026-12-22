"""Crossed pair test of transfer from recorded spaces to layout transitions."""
import argparse
import csv
import random
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby, combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOOK = HERE.parents[1] / 'index.html'
sys.path.insert(0, str(HERE.parent))
import model

EXCLUDE = model.PARTS | {129, 130}
with (ROOT / 'index.csv').open() as f:
    SOURCE = {int(r['order']): r for r in csv.DictReader(f)}

@dataclass(frozen=True)
class Cut:
    scan: int
    row: int
    cls: str
    left: tuple
    right: tuple
    lengths: tuple
    role: tuple
    def transition(self):
        return self.cls in ('entry', 'wrap')
    def key(self):
        return (self.scan, self.row, self.left[-1][0])
    def matched(self, other):
        return max(abs(a-b) for a,b in zip(self.lengths, other.lengths)) <= 15

def group(run):
    return tuple((ink,tuple((m[1],m[2]) for m in ms),ms[-1][3],ms[0][3])
                 for ink,items in groupby(run[5], lambda m:m[0]) for ms in [list(items)])

def clean(run):
    return all(m[1]!='?' and not m[4] for m in run[5])

def sites(pg):
    scan = pg['scan']
    previous = None
    reasons = iter(pg['divisions'])
    for row,kind,runs in pg['lines']:
        flags = [next(reasons) for _ in runs]
        if kind!='line' or 'inside' in flags:
            previous = None
            continue
        groups = [group(r) for r in runs]
        length = sum(map(len,groups))
        assert length == len(set(a[0] for g in groups for a in g))
        if previous and previous[0]+1==row and clean(runs[0]):
            n,last,ln,relation = previous
            yield Cut(scan,n,relation,last,groups[0],(ln,length),())
        for i,(l,r) in enumerate(zip(runs,runs[1:])):
            if l[1]!=r[1] or not (clean(l) and clean(r)):
                continue
            cls=r[2].rstrip('^')
            assert cls in ('clear','possible')
            yield Cut(scan,row,cls,groups[i],groups[i+1],(length,length),(i==0,i==len(runs)-2))
        previous = None
        if row not in pg['layout']['open'] and clean(runs[-1]):
            previous = (row,groups[-1],length,'entry' if flags[-1] else 'wrap')
    assert next(reasons,None) is None

def pairs(cuts):
    pools = defaultdict(list)
    for c in cuts:
        pools[c.cls,c.role].append(c)
    rng = random.Random(408 + cuts[0].scan) if cuts else None
    for (cls,_), pool in pools.items():
        if pool[0].transition():
            for a,b in combinations(pool,2):
                if a.row+1 < b.row:
                    yield a,b
        else:
            for a in pool:
                options = [b for b in pool if a.row!=b.row and a.matched(b)]
                for b in rng.sample(options,min(4,len(options))):
                    yield a,b

def encode(cuts, variant):
    ids = {}
    def features(group, left):
        x = tuple(t[1] if variant else tuple(m[0] for m in t[1]) for t in group)
        if left:
            x=x[::-1]
        z=[x[0],x[-1],x[1] if len(x)>1 else None,x,min(6,len(x))]
        return tuple(ids.setdefault((i,f),len(ids)) for i,f in enumerate(z))
    return {c.key(): (features(c.left,True), features(c.right,False)) for c in cuts}

def fit(matched, enc):
    # Store crossed and true frequencies together for all training pages and by omitted band.
    counts=defaultdict(Counter)
    for s, swaps in matched.items():
        if s in model.RESERVE:
            continue
        for a,b in swaps:
            if a.transition():
                continue
            l,r=enc[a.key()]
            x,y=enc[b.key()]
            counts[model.fold(s)].update((i,j,correct) for u,v,correct in (
                (l,r,1),(x,y,1),(l,y,0),(x,r,0)) for i in u for j in v)
    total=Counter()
    for c in counts.values():
        total.update(c)
    return total,counts

def scorer(total, omission):
    weights={}
    def weight(i,j):
        if (i,j) not in weights:
            h=total[i,j,1]-omission[i,j,1]
            m=total[i,j,0]-omission[i,j,0]
            weights[i,j]=(h-m)/(h+m+8)
        return weights[i,j]
    def compare(a,b):
        l,r=a
        x,y=b
        # Only interaction terms with a change on both sides survive a swap.
        vals=[weight(i,j)+weight(u,v)-weight(i,v)-weight(u,j)
              for i,u in zip(l,x) if i!=u for j,v in zip(r,y) if j!=v]
        return sum(vals)
    return compare

def coordinates(pages,cuts):
    out=[]
    for pg in pages:
        s=pg['scan']
        src=SOURCE[s]
        path=ROOT/src['file']
        assert path.is_file()
        boxes=defaultdict(list)
        for _,_,runs in pg['lines']:
            for r in runs:
                for m in r[5]:
                    boxes[m[0]].append(m[5])
        for c in cuts[s]:
            if not c.transition():
                continue
            record=dict(scan=s,folio=src['yale_label'],row=c.row,kind=c.cls)
            for name,g,n,t in [('left',c.left,c.lengths[0],c.left[-1]),('right',c.right,c.lengths[1],c.right[0])]:
                box=[str(fn(b[i] for a in g for b in boxes[a[0]])) for i,fn in enumerate((min,min,max,max))]
                record.update({name+'_length':n,name+'_inks':' '.join(str(a[0]) for a in g),
                               name+'_box':' '.join(box),name+'_link':f'{BOOK}#{s}/{t[0]}/{t[2 if name=="left" else 3]}'})
            out.append(dict(record,local=path,yale=src['yale_original_url']))
    return out

def evaluate(cuts, matched, reserve):
    scores=defaultdict(Counter)
    margins={}
    for variant in (False,True):
        enc=encode((c for page in cuts.values() for c in page),variant)
        total,counts=fit(matched,enc)
        for fold in ([0] if reserve else range(1,7)):
            score=scorer(total,counts[fold])
            for s, swaps in matched.items():
                if model.fold(s)!=fold:
                    continue
                for a,b in swaps:
                    x,y=enc[a.key()],enc[b.key()]
                    d=score(x,y)
                    limits=a.matched(b)
                    if a.transition():
                        key=(s,a.row,b.row)
                        if not variant:
                            margins[key]=dict(scan=s,kind=a.cls,row=a.row,second=b.row,within15=int(limits),
                                              near_equal=int(any(u[0]==v[0] for u,v in zip(x,y))),margin=round(d,8))
                        else:
                            margins[key]['variants']=round(d,8)
                    def add(name,d):
                        outcome='won' if d>1e-10 else 'lost' if d< -1e-10 else 'tied'
                        for kind in ([a.cls] if a.transition() else [a.cls,'interior']):
                            scores[s,name,kind][outcome]+=1
                    if not variant and a.transition():
                        add('all_lengths',d)
                    if not limits:
                        continue
                    if variant:
                        add('variants',d)
                        continue
                    add('groups',d)
                    if any(u[0]==v[0] for u,v in zip(x,y)):
                        add('near_equal',d)
                    add('near_only',score(tuple(u[:1] for u in x), tuple(u[:1] for u in y)))
        del total,counts,score,enc
    return scores,list(margins.values())

def summarize(scores,reserve):
    out=[]
    cells=defaultdict(dict)
    for (s,test,cls),v in sorted(scores.items()):
        n=v.total()
        rate=(v['won']+v['tied']/2)/n
        out.append(dict(scan=s,fold=model.fold(s),test=test,kind=cls,swaps=n,won=v['won'],
                        tied=v['tied'],lost=v['lost'],correct=round(rate,6)))
        cells[test,cls][s]=(rate,n)
    summary=[]
    for (test,cls),rates in sorted(cells.items()):
        summary.append(dict(test=test,kind=cls,scans=len(rates),swaps=sum(n for x,n in rates.values()),
                            correct=round(mean(x for x,n in rates.values()),6),
                            pooled=round(sum(x*n for x,n in rates.values())/sum(n for x,n in rates.values()),6)))
    contrasts=[]
    for test in sorted({k[0] for k in cells}):
        w,e=cells[test,'wrap'],cells[test,'entry']
        scans=sorted(set(w)&set(e))
        if not scans:
            continue
        delta=[w[s][0]-e[s][0] for s in scans]
        leaves=defaultdict(list)
        for s,d in zip(scans,delta):
            leaves[re.match(r'\d+',SOURCE[s]['yale_label']).group()].append(d)
        lo=hi=''
        if reserve:
            rng=random.Random(408)
            groups=list(leaves.values())
            dist=sorted(sum(sample)/len(sample) for _ in range(10000)
                        for sample in [[x for g in rng.choices(groups,k=len(groups)) for x in g]])
            lo,hi=round(dist[249],6),round(dist[9749],6)
        contrasts.append(dict(test=test,scans=len(scans),leaves=len(leaves),wraps=sum(w[s][1] for s in scans),
                              entries=sum(e[s][1] for s in scans),wrap=round(mean(w[s][0] for s in scans),6),
                              entry=round(mean(e[s][0] for s in scans),6),difference=round(mean(delta),6),
                              lower=lo,upper=hi,positive=sum(d>1e-10 for d in delta),pages=' '.join(map(str,scans))))
    return out,summary,contrasts

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--reserve',action='store_true')
    reserve=parser.parse_args().reserve
    pages=[p for p in model.book() if 3 <= p['scan'] <= 206 and p['scan'] not in EXCLUDE and (reserve or p['scan'] not in model.RESERVE)]
    cuts={p['scan']:list(sites(p)) for p in pages}
    matched={s:list(pairs(page)) for s,page in cuts.items()}
    coords=coordinates([p for p in pages if (p['scan'] in model.RESERVE)==reserve],cuts)
    scores,margins=evaluate(cuts,matched,reserve)
    rates,summary,contrasts=summarize(scores,reserve)
    for name,rows in [('scans',rates),('summary',summary),('contrast',contrasts),('sites',coords),('pairs',margins)]:
        model.write(HERE/(('reserve-' if reserve else 'development-')+name+'.tsv'),rows)

if __name__=='__main__':
    main()
