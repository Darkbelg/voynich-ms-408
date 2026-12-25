"""Look for repeatable long alternatives to an attached ending. Run from repo root."""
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
def sig(r):
    return tuple(m.strict+(':'+contacts[m.ink] if contacts.get(m.ink) else '') for m in r)
def desc(k):
    return ' / '.join(' '.join(t) if t else '-' for t in k)
def family(g):
    k=c.seq(g,False)
    for tri in (0,1):
        for cups in (1,2):
            if k==('G1',)*tri+('G87','G3')+('G296',)*cups+('G64','G75'):return f'{tri}T{cups}C'
    return ''
def insite(h,x):
    z=sum(x,[])
    return {h+k:v for k,v in dict(scan=z[0].scan,row=z[0].line,first=x[1][0].ink,
        inks=' / '.join(c.addr(g) for g in x),box=c.boxes(z),
        firm=int(f.solid(x)) if mode=='index' else '').items()}
def leaf(x):
    return f.block[x[0][0].scan]
summary=[]; pairs=[]; alt=[]; repetitions=[]
for mode in ('index','trial'):
    windows=defaultdict(list)
    cnt=Counter()
    for s,ll in f.book.items():
        for l in ll:
            if not l or l[0].kind!='line': continue
            u=list(c.units([l],mode))
            for i in range(len(u)-2):
                k=[]
                for g in u[i:i+6]:
                    if not all(m.certain and m.ink not in held and m.seg==u[i][0].seg for m in g):break
                    k.append(sig(g))
                    if len(k)<3:continue
                    x=u[i:i+len(k)]
                    windows[k[0],k[-1]].append((tuple(k[1:-1]),x))
                    cnt[len(k)-2,'total']+=1
    short=Counter(); ret=Counter(); wide=Counter(); match=Counter()
    for (l,r),sites in windows.items():
        for (u,x),(v,y) in combinations(sites,2):
            if len(u)!=len(v) or leaf(x)==leaf(y):continue
            cnt[len(u),'same_outer']+=1
            if u!=v:continue
            cnt[len(u),'identical']+=1
            if len(set((l,)+u+(r,)))==len(u)+2:cnt[len(u),'distinct']+=1
            if len(u)>1:
                repetitions.append(dict(mode=mode,groups=len(u),sequence=desc((l,)+u+(r,)),**insite('a_',x),**insite('b_',y)))
        for u,x in sites:
            if len(u)!=1 or len(u[0])<3:continue
            t=u[0][-1];base=u[0][:-1];k=len(base);fam=family(x[1])
            short[t]+=1
            if fam:short[fam]+=1
            has=False; got=False; useful=False
            for v,y in sites:
                if leaf(x)==leaf(y):continue
                has=True
                if v[0][:k]!=base: continue
                ext=(v[0][k:],)+v[1:]
                z=sum(ext,())
                if len(z)<4:continue
                got=True
                retain=t in (z[0],z[-1])
                echo=len(set(v))!=len(v) or any(g in (l,r,u[0]) for g in v[1:])
                clean=not (retain or echo)
                useful|=clean
                rec=dict(mode=mode,ending=t,family=fam,groups=len(v),extra=len(z),attached=int(len(ext[0])>0),
                    retained=int(retain),echo=int(echo),kept=int(clean),left=desc((l,)),short=desc(u),long=desc(v),
                    alternative=desc(ext),right=desc((r,)),**insite('s_',x),**insite('l_',y))
                pairs.append(rec)
            for tag in [t]+([fam] if fam else []):
                ret[tag]+=has;wide[tag]+=got;match[tag]+=useful
    for n in range(1,5):
        summary.append(dict(mode=mode,runs=n,windows=cnt[n,'total'],same_outside=cnt[n,'same_outer'],same_everywhere=cnt[n,'identical'],all_distinct=cnt[n,'distinct']))
    for t in sorted(short):
        a=[p for p in pairs if p['mode']==mode and t in (p['ending'],p['family'])]
        A=[p for p in a if p['kept']]
        same=diff=other=0
        groups=defaultdict(list)
        for p in A:groups[p['alternative']].append(p)
        for g in groups.values():
            for p,q in combinations(g,2):
                if p['left']==q['left'] or p['right']==q['right']:continue
                other+=1
                if len({f.block[i[b+'_scan']] for i in (p,q) for b in 'sl'})!=4:continue
                if p['short']==q['short']:same+=1
                else:diff+=1
        alt.append(dict(mode=mode,ending=t,short_sites=short[t],outer_match=ret[t],long_match=wide[t],kept_sites=match[t],
            pairs=len(a),kept_pairs=len(A),kept_multi=sum(p['groups']>1 for p in A),kept_multi_attached=sum(p['groups']>1 and p['attached'] for p in A),
            repeated_any_leaves=other,same_base=same,different_base=diff))
        if t=='G75' or t.endswith('C'):print(alt[-1])
for name,rows in [('pairs',pairs),('coverage',alt),('controls',summary),('repetitions',repetitions),('sources',[f.sources[s] for s in sorted(f.book) if s in f.sources])]:
    c.save(d/(name+'.tsv'),rows)
print(summary)
