"""From analysis/reading-book run python3 -m evidence.locality.measure."""
from collections import defaultdict
from itertools import groupby, permutations
from math import dist
from pathlib import Path
from random import Random
from statistics import mean

from evidence.model import rows, write, distance, PARTS
from evidence.arms.prepare import base as archived

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SETS = dict(rings=(127,134,{'ring'}), figures=(135,154,{'line'}),
            plants=(159,182,{'line'}), diagrams=(121,126,{'ring','turned','line'}))
METHODS = ['exact','marked','variants','single','G1','drop-first','drop-last','piece','together']
N = 19999

def codes(xs):
    return tuple(g for x in xs for g in x.codes)

def tags(xs):
    return tuple(m[2] for x in xs for m in x.ms)

def valid(xs):
    return len(xs)>=2 and all(x.codes for x in xs) and len(codes(xs))>=3

def labels(rr):
    """Queries are tuples of sequences so multipart queries can require simultaneous presence."""
    for r in rr:
        xs = r.sites
        if r.kind!='label' or not valid(xs):
            continue
        def emit(test, query, src=xs):
            return test, (query,), src
        q = codes(xs)
        yield emit('exact',q)
        yield emit('marked',q)
        yield emit('variants',(q,tags(xs)))
        if q[0]==87:
            yield emit('G1',(1,)+q)
        if valid(xs[1:]):
            yield emit('drop-first',codes(xs[1:]))
        if valid(xs[:-1]):
            yield emit('drop-last',codes(xs[:-1]))
        blocks = []
        start = 0
        for i,x in enumerate(xs,1):
            if x.reason or i==len(xs):
                blocks.append(xs[start:i])
                start = i
        if len(blocks)==1:
            yield emit('single',q)
        else:
            for block in blocks:
                if valid(block):
                    yield emit('piece',codes(block),block)
            if all(map(valid,blocks)):
                yield 'together',tuple(sorted(map(codes,blocks))),xs

def index(p,rr,kinds,wanted):
    """All hits regardless of editorial cuts. Note both edge marks separately."""
    idx = defaultdict(list)
    limit = max(map(len,wanted))
    for r in rr:
        if r.kind not in kinds:
            continue
        for _,grp in groupby(r.sites,key=lambda x:x.seg):
            frag = list(grp)
            gaps = [distance(a,b,r.kind) for a,b in zip(frag,frag[1:])]
            for i in range(len(frag)):
                q = ()
                for j in range(i,len(frag)):
                    x = frag[j]
                    if not x.codes or (i<j and gaps[j-1]>150):
                        break
                    q += x.codes
                    if len(q)>limit:
                        break
                    if q not in wanted:
                        continue
                    left = p['evidence'][frag[i-1].idx][0] if i else 'edge'
                    right = p['evidence'][x.idx][0] if j+1<len(frag) else 'edge'
                    marked = all(a in ('space','stop') for a in (left,right))
                    idx[q].append((frag[i:j+1],r.kind,marked,left,right,
                                   gaps[i-1] if i else '',gaps[j] if j<len(gaps) else ''))
    return idx

def hits(mode,query,idx):
    # For repeated pieces require disjoint occurrences. No order constraint.
    groups=[]
    for key in query:
        if mode=='variants':
            q,t = key
            g=[h for h in idx.get(q,[]) if tags(h[0])==t]
        else:
            g=[h for h in idx.get(key,[]) if mode!='marked' or h[2]]
        if not g:
            return []
        groups.append(g)
    if len(groups)==1:
        return groups[0]
    def disjoint(i,seen):
        if i==len(groups):
            return True
        for h in groups[i]:
            inks={a.ink for a in h[0]}
            if not inks & seen and disjoint(i+1,seen|inks):
                return True
        return False
    return [h for g in groups for h in g] if disjoint(0,set()) else []

def box(xs):
    return tuple(fn(x.box[i] for x in xs) for i,fn in enumerate((min,min,max,max)))

def centre(xs):
    a,b,c,d=box(xs)
    return ((a+c)/2,(b+d)/2)

def locate(prefix,p,xs):
    url=ROOT/'analysis/reading-book/index.html'
    fields=dict(first=xs[0].ink,last=xs[-1].ink,box=','.join(map(str,box(xs))),
                book=f"{url}#{p['scan']}/{xs[0].ink}/{xs[0].ms[0][3]}")
    return {prefix+'_'+k:v for k,v in fields.items()}

def random_test(mats):
    obs=sum(sum(row[i] for i,row in enumerate(m)) for m in mats)
    rng=Random(408)
    def score(m,perm):
        return sum(row[j] for row,j in zip(m,perm))
    if len(mats)==1:
        m=mats[0]
        scores=(score(m,perm) for perm in permutations(range(len(m))))
        n=k=0
    else:
        scores=(sum(score(m,rng.sample(range(len(m)),len(m))) for m in mats) for _ in range(N))
        n=k=1
    for v in scores:
        n+=1
        k+=v>=obs-1e-10
    return round(k/n,5)

def summary(name,mode,sets):
    mats=[]; own=[]; wrong=[]; counts=[]; wins=[]
    for scans,queries,match in sets:
        m=[]
        for s in scans:
            keys=queries[s][mode]
            own_hits=sum(bool(match[s,mode,key,s]) for key in keys)
            counts.append((own_hits,len(keys)))
            row=[sum(bool(match[s,mode,key,t]) for key in keys)/len(keys) if keys else 0 for t in scans]
            m.append(row)
            if keys:
                own.append(row[scans.index(s)])
                wrong.append(mean(v for v,t in zip(row,scans) if t!=s))
                wins.append(mean((v<own[-1])+0.5*(v==own[-1]) for v,t in zip(row,scans) if t!=s))
        mats.append(m)
    if own:
        return dict(section=name,query=mode,sources=len(own),queries=sum(b for a,b in counts),
                    found=sum(a for a,b in counts),pages_with_hit=sum(a>0 for a,b in counts),
                    own=round(mean(own),5),wrong=round(mean(wrong),5),
                    wins_half_ties=round(mean(wins),5),p_ge=random_test(mats))

def main():
    pages={p['scan']:p for p in archived() if 121<=p['scan']<=182 and p['scan'] not in PARTS}
    rr=rows(pages.values())
    tables=[]; sites=[]; tests=[]; near=[]; mainsets=[]
    for section,(lo,hi,kinds) in SETS.items():
        queries=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
        for s,runs in rr.items():
            if lo<=s<=hi and any(r.kind in kinds for r in runs):
                for mode,key,src in labels(runs):
                    queries[s][mode][key].append(src)
        scans=sorted(queries)
        wanted={q for s in scans for mode in METHODS if mode!='variants'
                for key in queries[s][mode] for q in key}
        indices={s:index(pages[s],rr[s],kinds,wanted) for s in scans}
        match={}
        for s in scans:
            p=pages[s]
            assert (ROOT/p['source']).exists()
            locs=[xs for group in queries[s]['exact'].values() for xs in group]
            for mode in METHODS:
                for key,sources in queries[s][mode].items():
                    for t in scans:
                        match[s,mode,key,t]=hits(mode,key,indices[t])
                    local=match[s,mode,key,s]
                    base=dict(section=section,query=mode,scan=s,folio=p['label'],
                              eligible_scans=len(scans),matched_scans=','.join(
                                  str(t) for t in scans if match[s,mode,key,t]),
                              copies=len(sources),local_windows=len(local))
                    tests.append(dict(**base,first_inks=','.join(str(xs[0].ink) for xs in sources)))
                    for src in sources:
                        for target,kind,marked,left,right,before,after in local:
                            sites.append(dict(**base,**locate('src',p,src),**locate('text',p,target),
                                layout=kind,marked=int(marked),left=left,right=right,
                                before=before,after=after,variants_equal=int(tags(src)==tags(target))
                                if mode in ('exact','marked','single','variants','piece') else '',
                                distance_px=round(dist(centre(src),centre(target)),1),
                                photo=str(ROOT/p['source']),yale=p['yale']))
                        if mode=='exact' and local and len(locs)>1:
                            def nearest(xs):
                                return min(dist(centre(xs),centre(h[0])) for h in local)
                            real=nearest(src)
                            wrong=[nearest(xs) for xs in locs if xs is not src]
                            near.append(dict(section=section,scan=s,src=src[0].ink,local_windows=len(local),
                                distance_px=round(real,1),alternatives=len(wrong),
                                controls_farther=sum(v>real for v in wrong),ties=wrong.count(real),
                                win=round(mean((v>real)+0.5*(v==real) for v in wrong),5)))
        sample=(scans,queries,match)
        if section!='diagrams':
            mainsets.append(sample)
        for mode in METHODS:
            tables.append(summary(section,mode,[sample]))
    for mode in METHODS:
        tables.append(summary('main',mode,mainsets))
    for name,data in [('scores',list(filter(None,tables))),('queries',tests),('sites',sites),('near',near)]:
        write(HERE/(name+'.tsv'),data)
if __name__=='__main__':
    main()
