"""Look up only picture choices, attachment boxes and visual grades in the older index."""
from collections import Counter, defaultdict
from itertools import groupby
import csv
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parents[1]))
from evidence.arms.prepare import base as book
from evidence.model import rows, write

def records(name):
    with (ROOT / 'analysis/plant-label-index' / name).open() as f:
        yield from csv.DictReader(f)

def inside(site, box):
    l, t, r, d = site.box
    x, y, u, v = box
    return 2*x <= l+r < 2*u and 2*y <= t+d < 2*v

def bounds(sites):
    return ' '.join(str(f(a.box[i] for a in sites)) for i, f in enumerate((min,min,max,max)))

def url(s, site):
    return f"{ROOT}/analysis/reading-book/index.html#{s}/{site.ink}/{site.ms[0][3]}"

def describe(s, sites):
    return dict(scan=s, start=sites[0].ink, end=sites[-1].ink, box=bounds(sites),
                physical=len(sites), expanded=sum(len(a.ms) for a in sites),
                unresolved=' '.join(str(a.ink) for a in sites if not a.codes),
                book=url(s,sites[0]), local=str(ROOT / pages[s-1]['source'].removeprefix('../../')),
                yale=pages[s-1]['yale'])

def codes(sites):
    return tuple(a.codes for a in sites)

def variants(sites):
    return tuple(tuple(m[2] for m in a.ms) for a in sites)

def labels(r):
    if r['box']=='-':
        return 'no box', []
    box=tuple(map(int,r['box'].split(',')))
    s=int(r['source_scan'])
    hits=[(row,[a for a in row.sites if inside(a,box)]) for row in rr[s] if row.kind=='label']
    hits=[(row,sites) for row,sites in hits if sites]
    if len(hits)!=1:
        return ('multiple labels' if hits else 'no detached label'), []
    row,sites=hits[0]
    i=row.sites.index(sites[0])
    if row.sites[i:i+len(sites)]!=sites:
        return 'nonconsecutive', []
    return ('complete' if sites==row.sites else 'partial'),sites

def targets():
    # Keep one text per folio. Illustration boxes are not text bounds.
    panels={}
    for r in records('herbal.csv'):
        f,s=r['folio'],int(r['scan'])
        x=int(r['left']) if 'panel' in r['position'] else 0
        y=int(r['right']) if 'panel' in r['position'] else pages[s-1]['width']
        assert panels.setdefault(f,(s,x,y))==(s,x,y)
    seen=set()
    for f,(s,x,y) in panels.items():
        dest[f]=s
        for row in rr[s]:
            if row.kind!='line':
                continue
            for _,g in groupby(row.sites,key=lambda a:a.seg):
                line=list(g)
                hit=[inside(a,(x,0,y,pages[s-1]['height'])) for a in line]
                if not any(hit):
                    continue
                assert all(hit) and (s,line[0].ink) not in seen
                seen.add((s,line[0].ink))
                for i,a in enumerate(line):
                    if not a.codes:
                        continue
                    length[f]+=1
                    for j in range(i,min(len(line),i+max_size)):
                        if not line[j].codes or (j>i and line[j].box[0]-line[j-1].box[2]>150):
                            break
                        key=codes(line[i:j+1])
                        if key in needed:
                            index[key][f].append((row.n,line,i,j+1))

def div(f,a):
    mark,status,_=pages[dest[f]-1]['evidence'][a.idx]
    return 'open' if status=='open' else mark

def limits(f,hit):
    row,line,i,j=hit
    left=div(f,line[i-1]) if i else 'edge'
    right=div(f,line[j-1]) if j<len(line) else 'edge'
    inside=[div(f,a) for a in line[i:j-1]]
    return left,right,inside

def single(f,h):
    left,right,inner=limits(f,h)
    return 'none' not in (left,right) and 'open' not in (left,right) and all(t=='none' for t in inner)

def identical(sites,h):
    _,line,i,j=h
    return variants(sites)==variants(line[i:j])

def pieces(n):
    for i in range(n):
        for j in range(i+3,n+1):
            if (i,j)!=(0,n):
                yield i,j

def disjoint(a,b):
    _,x,i,j=a
    _,y,k,l=b
    return x is not y or j<=k or l<=i

def score(sites,f):
    key=codes(sites)
    whole=index[key].get(f,[])
    result=dict(whole=bool(whole),variants=any(identical(sites,h) for h in whole),
                trial_single=any(single(f,h) for h in whole))
    n=len(sites)
    if n>=4:
        result['piece3']=any(f in index[key[i:j]] for i,j in pieces(n))
        result['unique_piece']=any(f in index[key[i:j]] and len(index[key[i:j]])==1
                                   for i,j in pieces(n))
    if n>=5:
        result['piece4']=any(f in index[key[i:j]] for i,j in pieces(n) if j-i>=4)
    if n>=7:
        result['piece6']=any(f in index[key[i:j]] for i,j in pieces(n) if j-i>=6)
        result['unique6']=any(f in index[key[i:j]] and len(index[key[i:j]])==1
                              for i,j in pieces(n) if j-i>=6)
    if n>=6:
        result['both']=any(disjoint(a,b) for cut in range(3,n-2)
                           for a in index[key[:cut]].get(f,[]) for b in index[key[cut:]].get(f,[]))
    return result

def examples(r,sites,f):
    n=len(sites)
    for i,j in [(0,n),*pieces(n)]:
        key=codes(sites[i:j])
        for h in index[key].get(f,[]):
            row,line,l,u=h
            left,right,inner=limits(f,h)
            gaps=[str(b.box[0]-a.box[2]) for a,b in zip(line[l:u-1],line[l+1:u])]
            yield dict(id=r['id'],folio=f,piece=f'{i+1}-{j}/{n}',whole=int(j-i==n),
                       label_first=sites[i].ink,label_last=sites[j-1].ink,
                       label_box=bounds(sites[i:j]),label_book=url(int(r['source_scan']),sites[i]),
                       row=row,**describe(dest[f],line[l:u]),variant_equal=int(identical(sites[i:j],h)),
                       left=left,internal=' '.join(inner),right=right,gaps_px=' '.join(gaps),
                       herbal_faces=len(index[key]),trial_single=int(single(f,h)))

def summarize(results):
    # All 7 rotations of each length block, independently chosen across blocks.
    out=[]
    for (group,metric),values in results.items():
        totals=Counter({0:1})
        for b in range(len(blocks)):
            block=Counter(sum(v[k] for a,v in values if a==b) for k in range(1,8))
            tmp=Counter()
            for a,n in totals.items():
                for x,m in block.items():
                    tmp[a+x]+=n*m
            totals=tmp
        actual=sum(v[0] for _,v in values)
        assert sum(totals.values())==7**len(blocks)
        total=sum(totals.values())
        out.append(dict(sample=group,test=metric,count=len(values),hits=actual,
                   wrong_average=f'{sum(a*n for a,n in totals.items())/total:.3f}',
                   wrong_at_least=f'{sum(n for a,n in totals.items() if a>=actual)/total:.4f}',
                   wrong_min=min(totals),wrong_max=max(totals)))
    return out

pages=book()
rr=rows(pages)
pairs=[{k:r[k] for k in ('id','source_scan','source_folio','box','target_scan','target_folio','confidence','grade')} for r in records('index.csv')]
mapped=[(r,*labels(r)) for r in pairs]
max_size=max(len(sites) for r,state,sites in mapped)
needed={codes(sites[i:j]) for r,state,sites in mapped for i,j in [(0,len(sites)),*pieces(len(sites))]}
length=Counter()
dest={}
index=defaultdict(lambda:defaultdict(list))
targets()
assert len(length)==128 and set(dest)-set(length)=={'f65r'}
faces=sorted(length,key=lambda f:(length[f],dest[f],f))
blocks=[faces[i:i+8] for i in range(0,len(faces),8)]
blockid={f:b for b,g in enumerate(blocks) for f in g}
write(HERE/'faces.tsv',[dict(block=blockid[f],folio=f,scan=dest[f],assigned=length[f]) for f in faces])
sites_table=[]
rare=[]
output=[]
results=defaultdict(list)
main_ids=set()
for r,state,sites in mapped:
    f=r['target_folio']
    assert dest[f]==int(r['target_scan'])
    row=dict(r,mapping=state)
    row["source_box"]=row.pop("box")
    if sites:
        row.update(describe(int(r['source_scan']),sites))
        assert Path(row['local']).exists(),row['local']
    output.append(row)
    if not sites or not all(a.codes for a in sites) or f not in blockid:
        continue
    chosen=blocks[blockid[f]]
    i=chosen.index(f)
    ordered=chosen[i:]+chosen[:i]
    values=[score(sites,face) for face in ordered]
    row.update(herbal_faces=len(index[codes(sites)]),controls=' '.join(ordered[1:]))
    for metric in values[0]:
        row[metric]=''.join(str(int(v[metric])) for v in values)
    groups=['all_mapped']
    if r['confidence']=='clear' and r['grade'] in ('partial','strong'):
        groups.append('allow_partial_box')
        if state=='complete':
            groups.append('primary')
            assert sites[0].ink not in main_ids
            main_ids.add(sites[0].ink)
            if r['grade']=='strong':
                groups.append('strong')
    row['samples']=' '.join(groups)
    for group in groups:
        for metric in values[0]:
            results[group,metric].append((blockid[f],[int(v[metric]) for v in values]))
    sites_table.extend(examples(r,sites,f))
    if 'primary' in groups:
        for alt,v in zip(ordered,values):
            if v.get('unique_piece'):
                rare.extend(dict(chosen=f,**ex) for ex in examples(r,sites,alt)
                            if ex['herbal_faces']==1 and not ex['whole'])
fields=list(dict.fromkeys(k for row in output for k in row))
write(HERE/'mapping.tsv',[{k:row.get(k,'') for k in fields} for row in output])
write(HERE/'selected.tsv',sites_table)
write(HERE/'rare.tsv',rare)
write(HERE/'summary.tsv',summarize(results))
print(Counter(r['mapping'] for r in output))
