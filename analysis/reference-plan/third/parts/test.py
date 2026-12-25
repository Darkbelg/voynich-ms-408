"""Cross-leaf edge switches in historical anatomical assignments and the current book."""
from collections import Counter,defaultdict
from pathlib import Path
from itertools import combinations
import re,csv,hashlib,random
D=Path(__file__).resolve().parent
A=D.parents[2]
T=A/'translation'
V=A/'dictionary/10-review/visual/symbols/current'
files={}
def rows(p):
    files[p]=hashlib.sha256(p.read_bytes()).hexdigest()
    with p.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def save(n,rs,keys=None):
    with (D/(n+'.tsv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys or list(rs[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rs)
def index(p,k='id'):
    return {r[k]:r for r in rows(p)}
labels=index(T/'reask-parts/captions.tsv')
register=index(T/'labels/register.tsv')
readers=[{r['id']:r['class'] for g in gs for r in rows(T/('part-'+g)/'observations.tsv')} for gs in ['ace','bdf']]
shelves={k:r['vessel'] for r in rows(T/'vessels/vessels.tsv') for k in r['drawings'].split()}
scans={x['scan'] for x in labels.values()}
codes=set(index(V/'key.tsv','code'))
held={x['ink'] for x in rows(V/'held.tsv') if x['scan'] in scans}
words={x['word']:x for x in rows(V/'words.tsv') if x['scan'] in scans}
loc=defaultdict(list)
for r in rows(V/'locations.tsv'):
    if r['word'] in words:loc[r['word']].append(r)
sources={r['order']:r for r in rows(A/'dictionary/10-review/corpus/sources.csv') if r['order'] in scans}
save('sources',list(sources.values()))
used=Counter(w for r in labels.values() for w in r['words'].split())
seq={}
leaf={}
meta=[]
marks=[]
for k,r in labels.items():
    assert readers[0][k]==r['first'] and readers[1][k]==r['second']
    assert r['agreed']==(r['first'] if r['first']==r['second'] else '-')
    assert register[k]['words']==r['words']
    mm=[m for w in r['words'].split() for m in loc[w]]
    assert set(r['ink'].split())=={m['ink'] for m in mm}
    assert int(r['unique'])==int(all(used[w]==1 for w in r['words'].split()))
    clean=bool(mm) and all(m['code'] in codes and m['tentative']=='0' and m['ink'] not in held for m in mm)
    assert int(r['complete'])==int(clean),(k,mm)
    leaf[k]=re.search(r'\d+',r['folio'])[0]
    meta.append(dict(r,leaf=leaf[k],shelf=shelves.get(k,''),file=sources[r['scan']]['file'],yale=sources[r['scan']]['yale_original_url']))
    marks.extend(dict(id=k,**m) for m in mm)
    if not clean:continue
    group=tuple((m['code'],) for m in mm)
    tagged=tuple(tuple(m[c] for c in ('code','variant','slants','return_variant','contact')) for m in mm)
    cuts=tuple(i for i in range(1,len(mm)) if mm[i-1]['word']!=mm[i]['word'])
    seq[k]=(group,tagged,cuts)
save('labels',meta);save('positions',marks)
def switches(ids,n,style):
    # For each direction use the longest unchanged portion of the indicated end.
    for a,b in combinations(ids,2):
        for edge in ['start','end']:
            def orient(k):
                mm=seq[k][style!='group']
                if edge=='start':mm=mm[::-1]
                cc=seq[k][2]
                if edge=='start':cc=tuple(len(mm)-c for c in cc[::-1])
                return mm,cc
            x,c=orient(a);y,d=orient(b)
            if x==y:continue
            i=next((i for i,(l,r) in enumerate(zip(x,y)) if l!=r),min(len(x),len(y)))
            if i<n or max(len(x),len(y))-i>2:continue
            if style=='cuts' and tuple(v for v in c if v<i)!=tuple(v for v in d if v<i):continue
            # Give a switch one orientation, in group order, before looking at anatomy.
            if x[i:]<y[i:]:l,r,p,q=a,b,x[i:],y[i:]
            else:l,r,p,q=b,a,y[i:],x[i:]
            yield (edge,p,q),x[:i],l,r
def across(a,b):
    return leaf[a]!=leaf[b] and labels[a]['scan']!=labels[b]['scan']
def replicated(pair,other):
    _,core,a,b=pair;_,alt,c,d=other
    return core!=alt and all(across(x,y) for x,y in combinations([a,b,c,d],2))
def printids(mm,edge):
    return ' '.join('/'.join(t).rstrip('/') for t in (mm if edge=='end' else mm[::-1]))
summary=[];examples=[];repeats=[];draws=[]
for sample,reader in [('clear','agreed'),('clear','first'),('clear','second'),('inclusive','agreed')]:
    parts={k:r[reader] for k,r in labels.items() if k in seq and r['unique']=='1' and r[reader] in ['blade','both','root'] and (r['status']=='clear' or sample=='inclusive' and r['status']=='uncertain')}
    for n in [3,2]:
        for style in ['group','tags','cuts']:
            settings=dict(sample=sample,reader=reader,minimum=n,style=style)
            pairs=list(switches(parts,n,style))
            blocks=defaultdict(list);counts=Counter()
            for item in pairs:
                key,core,a,b=item;edge,p,q=key
                typ='across' if across(a,b) else 'local'
                counts[(typ,parts[a]!=parts[b])]+=1
                if typ=='across':blocks[key].append(item)
                examples.append(dict(**settings,scope=typ,edge=edge,left=a,right=b,part_a=parts[a],part_b=parts[b],core=printids(core,edge),change_a=printids(p,edge),change_b=printids(q,edge)))
            trials=[];hits=0
            for key,collection in blocks.items():
                for x,y in combinations(collection,2):
                    if not replicated(x,y):continue
                    a,b=x[-2:];c,d=y[-2:];trials.append((a,b,c,d))
                    an=[parts[v] for v in (a,b,c,d)]
                    hit=an[:2]==an[2:] and an[0]!=an[1]
                    hits+=hit
                    repeats.append(dict(**settings,edge=key[0],a=a,b=b,c=c,d=d,classes=' '.join(an),hit=int(hit)))
            summary.append(dict(**settings,labels=len(parts),local_fixed=counts['local',False],local_changed=counts['local',True],across_fixed=counts['across',False],across_changed=counts['across',True],four_leaf_trials=len(trials),hits=hits))
            if trials:
                strata=defaultdict(list)
                for k in parts:strata[(labels[k]['scan'],shelves.get(k,k))].append(k)
                rng=random.Random(24122026)
                ns=[]
                for _ in range(1999):
                    val=dict(parts)
                    for g in strata.values():
                        if len(g)>=2:
                            sh=[parts[k] for k in g];rng.shuffle(sh)
                            val.update(zip(g,sh))
                    ns.append(sum(val[a]!=val[b] and val[a]==val[c] and val[b]==val[d] for a,b,c,d in trials))
                draws.append(dict(**settings,observed=hits,geq=sum(v>=hits for v in ns),trials=len(ns),distribution=str(dict(sorted(Counter(ns).items())))))
save('summary',summary);save('pairs',examples)
save('replicated',repeats,'sample reader minimum style edge a b c d classes hit'.split())
save('shuffles',draws,'sample reader minimum style observed geq trials distribution'.split())
(D/'sources.sha256').write_text(''.join(f'{v}  {p.relative_to(A.parent)}\n' for p,v in files.items()))
# Exploratory controls for the disputed ring/curl contrast and a same-leaf near miss.
excluded={'F005','F077','F118','F052'}
explore=[]
for k,r in labels.items():
    if k not in seq or r['unique']!='1' or r['status']!='clear' or r['agreed']=='-':continue
    mm=[g[0] for g in seq[k][0]]
    if mm[-1] not in ('G75','G87','G799'):continue
    x,y,u,v=map(int,r['drawing'].split()); a,b,c,d=map(int,r['box'].split())
    explore.append(dict(id=k,leaf=leaf[k],folio=r['folio'],shelf=shelves.get(k,''),classif=r['agreed'],
                        selected=int(k in excluded),ending=mm[-1],last3=' '.join(mm[-3:]),
                        centre_x=round(((a+c)/2-x)/(u-x),3),centre_y=round(((b+d)/2-y)/(v-y),3),
                        ink=r['ink'],box=r['box']))
save('ending',explore)
def tab(where):
    result=[]
    for end in ('G75','G87','G799'):
        part=Counter(r['classif'] for r in where if r['ending']==end)
        result.append(dict(ending=end,both=part['both'],blade=part['blade'],root=part['root']))
    return result
save('controls',[dict(subset=part,**r) for part,cond in [('all',lambda x:True),('other',lambda x:not x['selected']),
                    ('other_99',lambda x:not x['selected'] and x['leaf']=='99'),
                    ('other_outside_99',lambda x:not x['selected'] and x['leaf']!='99')] for r in tab([e for e in explore if cond(e)])])
by_leaf=Counter((leaf[k],r['agreed']) for k,r in labels.items() if k in seq and r['unique']=='1' and r['status']=='clear' and r['agreed']!='-')
save('leaf', [dict(leaf=l,**{v:by_leaf[l,v] for v in ['root','blade','both']}) for l in sorted(set(leaf.values()),key=int)])
