"""Whole-group rivals and every transfer, including controls."""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parents[1]/'fourth/full'))
import find as f
c=f.c
contacts={int(r['ink']):r['contact'] for r in c.rows(c.VIS/'locations.tsv') if r['code']=='G13'}
held={int(r['ink']) for r in c.rows(c.VIS/'held.tsv')}
def sig(r):return tuple(m.strict+(':'+contacts[m.ink] if contacts.get(m.ink) else '') for m in r)
def desc(k):return ' / '.join(' '.join(t) if t else '-' for t in k)
def leaf(x):return f.block[x[0][0].scan]
def site(h,x):
    return {h+k:v for k,v in dict(scan=x[0][0].scan,row=x[0][0].line,first=x[1][0].ink,
        inks=' / '.join(c.addr(g) for g in x),box=c.boxes(sum(x,[])),
        firm=int(f.solid(x))).items()}
def transfers(records,whole=False):
    variants=defaultdict(list)
    for p in records:
        if p['mode']!='index' or not int(p['kept']):continue
        variants[p['ending'],p['short'] if whole else '',p['alternative']].append(p)
    for cases in variants.values():
        for p,q in combinations(cases,2):
            if p['left']==q['left'] or p['right']==q['right']:continue
            if len({f.block[int(i[b+'_scan'])] for i in (p,q) for b in 'sl'})!=4:continue
            yield {h+k:v for h,t in (('a_',p),('b_',q)) for k,v in t.items()}
repeats=list(transfers(c.rows(d/'pairs.tsv')))
c.save(d/'repeats.tsv',repeats)
windows=defaultdict(list)
for s,ll in f.book.items():
    for l in ll:
        if not l or l[0].kind!='line': continue
        u=list(c.units([l]))
        for i in range(len(u)-2):
            k=[]
            for g in u[i:i+6]:
                if not all(m.certain and m.ink not in held and m.seg==u[i][0].seg for m in g):break
                k.append(sig(g))
                if len(k)<3:continue
                windows[k[0],k[-1]].append((tuple(k[1:-1]),u[i:i+len(k)]))
A=('G1','G87','G3','G75')
B=('G1','G87','G3','G296','G64','G75')
C=('G1','G87','G54')
focus={(A,):'short',(B,):'first',(A,C):'short_plus_last',(B,C):'both',(C,):'last'}
exc={f.block[n] for n in (138,140,147,195)}
allpairs=[]; seen=[]; comparison=[]
for (l,r),sites in windows.items():
    for u,x in sites:
        if u in focus:
            seen.append(dict(form=focus[u],left=desc((l,)),right=desc((r,)),outside=int(leaf(x) not in exc),**site('',x)))
        if len(u)!=1 or len(u[0])<3:continue
        for v,y in sites:
            if leaf(x)==leaf(y):continue
            if u==(A,) and v in focus:
                comparison.append(dict(form=focus[v],outside=int(leaf(x) not in exc and leaf(y) not in exc),left=desc((l,)),right=desc((r,)),**site('s_',x),**site('l_',y)))
            if len(sum(v,()))<len(u[0])+3 or len(set(v))!=len(v) or any(t in (l,r,u[0]) for t in v):continue
            allpairs.append(dict(mode='index',kept=1,ending=u[0][-1],short=desc(u),alternative=desc(v),groups=len(v),
                  left=desc((l,)),right=desc((r,)),**site('s_',x),**site('l_',y)))
trans=list(transfers(allpairs,True))
c.save(d/'whole.tsv',trans)
c.save(d/'focus.tsv',comparison)
c.save(d/'sites.tsv',seen)
count=Counter(p['ending'] for p in allpairs)
c.save(d/'whole-counts.tsv',[dict(ending=k,eligible_pairs=n,transfers=sum(p['a_ending']==k for p in trans),
    distinct_exchanges=len(set((p['a_short'],p['a_alternative']) for p in trans if p['a_ending']==k))) for k,n in count.most_common()])

print(len(trans),len(allpairs),Counter(p['form'] for p in seen),Counter(p['form'] for p in seen if p['outside']))
print(Counter(p['form'] for p in comparison),Counter(p['form'] for p in comparison if p['outside']))
print(Counter((p['a_short'],p['a_alternative']) for p in trans if p['a_ending']=='G75'))

detail=[]
for scan,line in [(195,6),(147,13),(138,35),(140,31),(152,5),(145,29),(140,5)]:
    for l in f.book[scan]:
        if not l or l[0].kind!='line' or l[0].line!=line:continue
        for g in c.units([l]):
            detail.append(dict(scan=scan,folio=f.sources[scan]['yale_label'],row=line,word=g[0].word,inks=c.addr(g),
                aliases=' / '.join(' '.join(map(str,m.aliases)) or '-' for m in g),
                box=c.boxes(g),before=f.words[g[0].word]['before'],after=f.words[g[-1].word]['after'],
                assigned=desc((sig(g),)),tentative=' '.join(str(m.ink) for m in g if m.tentative)))
c.save(d/'lines.tsv',detail)
