"""Which long spelling found on other leaves locates an inscription's own text?"""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import permutations
import sys, hashlib
P=Path(__file__).resolve().parent
A=P.parents[2]
T=A/'translation'
J=A/'reference-plan/third'
sys.path.insert(0,str(T))
import corpus as c
def ids(xs):return ' '.join(map(str,xs))
def out(name,rows):
    c.save(P/(name+'.tsv'),rows or [dict(matches='none')])
pairs={'V14':[('F054',96)],'V16':[('F061',95)],'V22':[('F094',174)],'V38':[('F203',74),('F204',4)],'V39':[('F205',94),('F206',64)],'V41':[('F212',36)]}
R=c.rows
reg=c.VIS
pp=c.pages()
held={int(r['word']) for r in R(reg/'held.tsv')}
word={int(r['word']):r for r in R(reg/'words.tsv')}
key={r['code'] for r in R(reg/'key.tsv')}
ok=lambda g:all(m.certain and m.word not in held and m.base in key and word[m.word]['status']=='comparable' for m in g)
B={r['vessel'] for r in R(P.parents[1]/'roster.tsv') if r['role'] not in {'no_block','check'}}
ban={int(w) for r in R(T/'labels/queries.tsv') for w in r['words'].split()}|{int(r['run']) for r in R(T/'vessels/inscriptions.tsv') if r['run']}
block={int(w):r['vessel'] for r in R(T/'paired_labels/blocks.tsv') if r['vessel'] in B for w in r['words'].split()}
captions=list(R(J/'pools/inventory.tsv'))
cp={int(w) for r in captions for w in r['words'].split()}
s0=Counter(int(r['scan']) for r in R(A/'herbal-index/voynich.tsv') if r['id'].startswith('H'))
large={s for s,n in s0.items() if n==1}
stars=set(range(183,206))|{115,116}
byword={};dest=defaultdict(list);lines={}
for s,ll in pp.items():
    for line in ll:
        skip=any(m.word in cp for m in line)
        for g in c.units([line]):
            w=g[0].word;byword[w]=g
            if line[0].kind!='line' or not ok(g) or w in ban:continue
            if s in large and g[0].seg<100 and word[w]['rotation']=='0' and word[w]['register']=='leaf':d=s
            elif s in stars:d='stars'
            elif w in block:d=block[w]
            elif 135<=s<=154 and not skip:d=s
            else:continue
            dest[d].append(g)
            lines.setdefault((d,s,g[0].line,g[0].seg),{})[w]=g
assert len(B)==33 and all(dest[k] for k in B) and len(large)==119
cases={'pool':[],'plant':[]}
for r in captions:
    if r['use']!='1':continue
    g=byword[int(r['words'])]
    assert r['ink']==c.addr(g)
    if not ok(g): continue
    cases['pool'].append((str(g[0].ink),int(r['scan']),g))
for r in R(J/'parts/labels.tsv'):
    if r['status']!='clear' or r['complete']!='1' or r['shelf'] not in B:continue
    g=[m for w in r['words'].split() for m in byword[int(w)]]
    if not ok(g): continue
    cases['plant'].append((r['id'],r['shelf'],g))
targets={'pool':list(range(135,155)),'plant':sorted(B)}
sheets=[(135+i,154-i,136+i,153-i) for i in range(0,10,2)]
def mode_seq(g):
    return tuple(m.strict if strict or m.base=='G13' else m.base for m in g)
def index(gs):
    a=defaultdict(list)
    for g in gs:a[mode_seq(g)].append(g)
    return a
def subsets(forms):
    result=defaultdict(list)
    for f in forms:
        for i in range(2,len(f)-1):result[f[:i]].append(f)
    return result
def predict(f,model,stem):
    options=[z for z in stem[f[:-1]] if z[len(f)-1]!=f[-1]]
    if not options:return ()
    k=max(len(model[z]) for z in options)
    best=[z for z in options if len(model[z])==k]
    return best[0] if len(best)==1 else ()
def addr(g):
    return c.addr(g)+' / '+c.boxes(g)
def edge(g):
    return word[g[0].word]['before']+' '+word[g[-1].word]['after']
def curl(f):return f[-1]=='G75'
def plural(gs):
    return ' | '.join(addr(g) for g in gs)
detail=[];summary=[];chains=[];linked=[];score=[];allfree=[]
for strict in (False,True):
    method='tagged' if strict else 'pooled'
    z=defaultdict(dict,{d:index(gs) for d,gs in dest.items()})
    al=index(g for d in sorted(large)+['stars'] for g in dest[d])
    stem=subsets(al)
    alternatives={d:subsets(f) for d,f in z.items()}
    for study,cc in cases.items():
        dests=targets[study];ds=[]
        for i,home,g in cc:
            f=mode_seq(g)
            if len(f)<3:continue
            q=predict(f,al,stem)
            anylong={d:[h for h in alternatives[d][f[:-1]] if h[len(f)-1]!=f[-1]] for d in dests}
            avail=[d for d in dests if q and q in z[d]]
            literal=[d for d in dests if f in z[d]]
            free=[d for d in dests if anylong[d]]
            if anylong[home]:
                for h in anylong[home]:
                    allfree.append(dict(mode=method,study=study,case=i,home=home,source=addr(g),curl=int(curl(f)),predicted=int(h==q),literal=int(home in literal),training=len(al.get(h,[])),occurrences=plural(z[home][h]),edges=' | '.join(edge(a) for a in z[home][h]),destinations=ids(d for d in dests if h in z[d])))
            detail.append(dict(mode=method,study=study,case=i,home=home,source=addr(g),curl=int(curl(f)),length=len(f),training_short=len(al.get(f,[])),training_long=len(al.get(q,[])),first_training=addr(al[q][0]) if q else '',gain=len(q)-len(f) if q else '',keeps_curl=int(curl(q)) if q else '',exact=ids(literal),predicted=ids(avail),any_long=ids(free),local=plural(z[home].get(q,[])),new=int(home in avail and home not in literal)))
            ds.append((home,curl(f),q,avail,literal,free))
        for flag in (1,0):
            samples=[r for r in ds if r[1]==flag]
            for what in ('literal','predicted','new','new_without_curl','any_new'):
                def choices(r):
                    home,tip,q,hits,lit,free=r
                    if what=='literal':return set(lit)
                    if what=='predicted':return set(hits)
                    if what=='new_without_curl' and q and curl(q):return set()
                    return set(free if what=='any_new' else hits)-set(lit)
                data=[(r[0],choices(r)) for r in samples]
                if study=='pool':
                    maps=[dict(zip(sum(sheets,()),sum(u,()))) for u in permutations(sheets)]
                else:
                    maps=[dict(zip(dests,dests[k:]+dests[:k])) for k in range(len(dests))]
                totals=[sum(m[d] in hits for d,hits in data) for m in maps]
                summary.append(dict(mode=method,study=study,curl=flag,test=what,captions=len(data),decisions=sum(bool(r[2]) for r in samples),possible=sum(bool(hits) for d,hits in data),local=totals[0],unique=sum(hits=={d} for d,hits in data),mean=round(sum(totals)/len(totals),3),at_least=sum(n>=totals[0] for n in totals),maps=len(totals)))
    star=z['stars'];basis=subsets(star)
    for kind in ('short_vessel','short_plant'):
        for flag in (1,0):
            scores={}
            for v in pairs:
                for u,items in pairs.items():
                    local=Counter()
                    for obj,n in items:
                        a,b=(v,n) if kind=='short_vessel' else (n,v)
                        seen=set()
                        for f,gs in z[a].items():
                            if len(f)<3 or curl(f)!=flag:continue
                            q=predict(f,star,basis)
                            for h in alternatives[b][f[:-1]]:
                                if h[len(f)-1]==f[-1]:continue
                                seen.add('free')
                                if h==q:seen.add('chosen')
                                if v==u:
                                    linked.append(dict(mode=method,test=kind,curl=flag,block=v,picture=obj,scan=n,short=plural(gs),long=plural(z[b][h]),gain=len(h)-len(f),trained=int(h==q),training=addr(star[q][0]) if q else '',same_short=int(f in z[b]),same_long=int(h in z[a]),short_sites=sum(f in z[r] for r in (B if kind=='short_vessel' else large)),long_sites=sum(h in z[r] for r in (large if kind=='short_vessel' else B))))
                        local.update(seen)
                    scores[v,u]=local
            for pred in ('chosen','free'):
                sums=[sum(scores[v,u][pred] for v,u in zip(pairs,us)) for us in permutations(pairs)]
                score.append(dict(mode=method,test=kind,curl=flag,prediction=pred,actual=sums[0],mean=round(sum(sums)/len(sums),3),at_least=sum(n>=sums[0] for n in sums),total=len(sums)))
for name,data in [('predictions',detail),('summary',summary),('local',allfree),('links',linked),('assignments',score)]:out(name,data)
inputs=[A/'reading-book/readings.js',T/'corpus.py',T/'paired_labels/blocks.tsv',T/'labels/queries.tsv',T/'vessels/inscriptions.tsv',P.parents[1]/'roster.tsv',J/'parts/labels.tsv',J/'pools/inventory.tsv',A/'herbal-index/voynich.tsv',*[reg/name for name in ['locations.tsv','words.tsv','held.tsv','key.tsv']]]
out('inputs',[dict(file=str(f.relative_to(A.parent)),sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in inputs])
