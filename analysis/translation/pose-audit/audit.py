"""Reconstruct the caption matches, then change the unit of permutation."""
from pathlib import Path
from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from math import perm,comb,prod
from fractions import Fraction
import sys
import json
from hashlib import sha256
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as c
def put(name,v):c.save(D/(name+'.tsv'),v)
old=D.parents[1]/'grounding/results/captions.tsv'
placed={int(r['run']) for r in c.rows(old) if r['kind']=='figures'}
S=range(135,155)
sides=[(135+i,154-i) for i in range(10)]
sheets=[sum(sides[i:i+2],()) for i in range(0,10,2)]
def seq(a):return ' '.join(map(str,a))
def sign(g,pool=True):
    return tuple('G3' if pool and m.base=='G3' else m.strict for m in g) if all(m.certain for m in g) else ()
def item(g,kind,row,tag):
    return dict(scan=g[0].scan,role=kind,tag=tag,row=row,ink=c.addr(g),box=c.boxes(g),
                words=seq(dict.fromkeys(m.word for m in g)),actual=seq(sign(g,False)),
                detail=json.dumps([[m.ink,m.part,m.box,m.aliases,m.components] for m in g],separators=(',',':')))
M=('G87','G3','G296','G64','G75')
N=('G87','G3','G87','G54')
focus=(M,N)
def data():
    pp=c.pages()
    cp={s:[] for s in S};txt={s:[] for s in S}
    for s in S:
        for l in pp[s]:
            v=[g for g in c.units([l]) if g[0].word in placed or l[0].kind=='label']
            cp[s]+=v
            if l[0].kind=='line' and not v:txt[s].append(l)
    assert Counter(c.addr(g) for v in cp.values() for g in v)==Counter(r['ink'] for r in c.rows(D.parent/'outlets/captions.tsv'))
    return cp,txt
def clip(g,pool,pf):
    z=sign(g,pool)
    if pf and z[:1]!=('G1',):return ()
    z=z[pf:]
    return z if len(z)>=3 and z[0]=='G87' else ()
def build(cp,txt,pool=True,pf=1,first=0,gap=0,mode='index'):
    labels={s:{z for g in cp[s] if (z:=clip(g,pool,0))} for s in S}
    prose=defaultdict(set);caps=defaultdict(set)
    for s in S:
        for p in permutations(labels[s],2):caps[p].add(s)
        for l in txt[s][:(first or None)]:
            v=list(c.units([l],mode))
            z=[clip(g,pool,pf) for g in v]
            for i,a in enumerate(z):
                if not a:continue
                for j in range(i+1,min(i+2+gap,len(v))):
                    b=z[j]
                    if b and a!=b and (j==i+1 or sign(v[i+1],pool)):prose[a,b].add(s)
    candidates={p:(v,prose[p]) for p,v in sorted(caps.items()) if min(len(v),len(prose[p]))>=2}
    return labels,caps,prose,candidates
def tests(db,scheme,good):
    # All observations are invariant to permutations of non-contributing
    # pages and sheets. Enumerate only placements of contributing units.
    active=sorted(set().union(*(v for v,t in db.values())))
    if scheme in ('pages','eligible'):
        universe=S if scheme=='pages' else good
        for permuted in permutations(universe,len(active)):yield dict(zip(active,permuted))
    else:
        units=sheets if scheme!='side' else sides
        source=[i for i,t in enumerate(units) if set(t)&set(active)]
        for dest in permutations(range(len(units)),len(source)):
            options={'sheet':[0],'sheet_flip':[0,2],'sheet_turn':[0,1,2,3],'side':[0,1]}[scheme]
            for how in product(options,repeat=len(source)):
                yield {s:units[j][k^h] for i,j,h in zip(source,dest,how) for k,s in enumerate(units[i])}
def exact(db,scheme,good):
    n=any_hit=target_hit=0
    for ass in tests(db,scheme,good):
        hits=[p for p,(v,t) in db.items() if sum(ass[s] in t for s in v)>=2]
        n+=1;any_hit+=bool(hits);target_hit+=focus in hits
    return dict(shuffle=scheme,assignments=n,any_pair=any_hit,focus_pair=target_hit,any_rate=round(any_hit/n,8),focus_rate=round(target_hit/n,8))
def compare(cp,txt):
    table=[];stats=[];profiles=[]
    oldr=list(c.rows(D.parent/'outlets/comparisons.tsv'))
    oldm=list(c.rows(D.parent/'outlets/matched.tsv'))
    for mode,pool,pf,first,gap in product(['index','trial'],[True,False],[1,0],[0,4],[0,1]):
        params=dict(mode=mode,pool=int(pool),prefix=pf,first=first,gap=gap)
        labels,caps,prose,db=build(cp,txt,pool,pf,first,gap,mode)
        good=[s for s in S if len(labels[s])>=2]
        count=sum(len(v&t)>=2 for v,t in db.values())
        profiles.append(dict(**params,eligible=len(db),repeats=count,
                        focus_labels=seq(sorted(caps[focus])),focus_prose=seq(sorted(prose[focus])),focus_same=seq(sorted(prose[focus]&caps[focus]))))
        if mode!='index' or not pool:continue
        def same(r):return tuple(map(int,[r['prefix'],r['first'],r['gap_up_to']]))==(pf,first,gap)
        rr=[r for r in oldr if same(r)]
        assert db=={(tuple(r['left'].split()),tuple(r['right'].split())):(set(map(int,r['labels'].split())),set(map(int,r['prose'].split()))) for r in rr}
        r,=[r for r in oldm if same(r)]
        assert (len(db),count)==(int(r['eligible']),int(r['any_pair_repeats']))
        for scheme in ['pages','eligible','sheet','sheet_flip','sheet_turn','side']:
            stats.append(dict(**params,observed=count,**exact(db,scheme,good)))
    put('versions',profiles);put('permutations',stats)
def chance(lines,pair):
    # For A != B any intersecting adjacent occurrences are impossible.
    # Count sets of disjoint edges on the line paths and use inclusion-exclusion.
    counts=Counter(x for l in lines for x in l if x)
    n=counts.total()
    a,b=map(counts.get,pair)
    a=a or 0;b=b or 0
    r=min(a,b)
    ways=[1]+[0]*max(1,r)
    for l in lines:
        previous=ways[:]
        for x,y in zip(l,l[1:]):
            if x and y:
                previous,ways=ways,[1]+[ways[i]+previous[i-1] for i in range(1,len(ways))]
            else:previous=ways
    p=sum((Fraction((-1)**(j-1)*ways[j]*perm(a,j)*perm(b,j),perm(n,2*j)) for j in range(1,r+1)),Fraction(0))
    return dict(n=n,a=a,b=b,edges=ways[1],prob=p)
def rarity(cp,txt):
    ev=[];pages=[];linked=[];shared=[];null=[]
    labs,cap,prose,db=build(cp,txt)
    for first in (0,4):
        lines={s:[[clip(g,True,1) for g in c.units([l])] for l in txt[s][:(first or None)]] for s in S}
        for s in S:
            f=chance(lines[s],focus)
            pages.append(dict(first=first,scan=s,sheet=min(s-135,154-s)//2+1,mate=289-s,captions=len(cp[s]),eligible=len(labs[s]),A=int(M in labs[s]),B=int(N in labs[s]),**f))
        for p,v in sorted(cap.items()):
            if len(v)<2:continue
            pp={s:chance(lines[s],p)['prob'] for s in v}
            # Exact Poisson-binomial tail for >=2 matches in labelled pages.
            f=[Fraction(1)]
            for q in pp.values():
                f=[(1-q)*t+q*u for t,u in zip(f+[0],[0]+f)]
            prob=sum(f[2:])
            null.append(dict(first=first,left=seq(p[0]),right=seq(p[1]),labels=seq(sorted(v)),possible=seq(sorted(s for s in v if pp[s])),focus=int(p==focus),chance=float(prob)))
        for s,t in combinations(S,2):
            def ordered(l):return {(x,y) for row in l for x,y in zip(row,row[1:]) if x and y and x!=y}
            a,b=ordered(lines[s]),ordered(lines[t])
            common=a&b
            linked.append(dict(first=first,s=s,t=t,side=int(s+t==289),both_possible=int(min(len(labs[s]),len(labs[t]))>=2),
                             s_text=len(a),t_text=len(b),common_text=len(common),common_captions=len(labs[s]&labs[t]),
                             both=sum(set(p)<=labs[s]&labs[t] for p in common)))
            if s+t==289:
                for p in sorted(common):
                    shared.append(dict(first=first,s=s,t=t,left=seq(p[0]),right=seq(p[1]),labels=int(set(p)<=labs[s]&labs[t])))
    for s in S:
        for g in cp[s]:
            if sign(g) in focus+(N+('G75',),):ev.append(item(g,'caption',g[0].line,{M:'A',N:'B',N+('G75',):'B with final G75'}[sign(g)]))
        for i,l in enumerate(txt[s],1):
            v=list(c.units([l]));z=[sign(g) for g in v]
            for j in range(len(v)-1):
                for pf,gap in product([0,1],[0,1]):
                    k=j+1+gap
                    if k>=len(v) or not all(z[j:k+1]):continue
                    p=clip(v[j],True,pf),clip(v[k],True,pf)
                    if pf and not gap and p==(M[:2]+('G296',)+M[2:],N):ev.append(item(sum(v[j:k+1],[]),'text',i,'two cups then B, both with G1'))
                    if p in [focus,focus[::-1]]:
                        ev.append(item(sum(v[j:k+1],[]),'text',i,('AB' if p==focus else 'BA')+f' prefix {pf} gap {gap}'))
    put('pages',pages);put('pairs',linked);put('common',shared);put('order',null);put('evidence',ev)
    for f in [0,4]:
        print(f,'null',len([r for r in null if r['first']==f]),sum(r['chance']>0 for r in null if r['first']==f),sum(r['chance'] for r in null if r['first']==f),next(r['chance'] for r in null if r['first']==f and r['focus']))
        print('sides',[(x['s'],x['t'],x['common_text'],x['common_captions'],x['both']) for x in linked if x['side'] and x['first']==f])
    summary=[]
    for i,side in enumerate(sides):
        s,t=side
        summary.append(dict(sheet=i//2+1,side=i%2+1,left=s,right=t,labels_left=len(labs[s]),labels_right=len(labs[t]),
            eligible=int(min(len(labs[s]),len(labs[t]))>=2),one_cup_both=int(M in labs[s]&labs[t]),crossing_both=int(N in labs[s]&labs[t]),
            common_captions=' / '.join(map(seq,sorted(labs[s]&labs[t]))),
            text_both=int({s,t}<=prose[focus]),text_two_both=int({s,t}<=prose[M[:2]+('G296',)+M[2:],N])))
    put('sides',summary)
    photos=[dict(r,file='../'+r['file']) for r in c.rows(D.parents[1]/'grounding/sources.tsv') if int(r['order']) in S]
    for r in photos:assert (D/r['file']).stat().st_size==int(r['bytes'])
    put('sources',photos)
    src=next(r for r in c.rows(D.parents[1]/'bouchard-overlap/sources.csv') if r['local_path'].endswith('2026-11-18-baigneuses-et-conduits/corpus/RAPPORT.md'))
    src['local_path']='../../bouchard-overlap/'+src['local_path']
    assert sha256((D/src['local_path']).read_bytes()).hexdigest()==src['sha256']
    put('precedent',[src])
if __name__=='__main__':
    cp,txt=data()
    compare(cp,txt)
    rarity(cp,txt)
