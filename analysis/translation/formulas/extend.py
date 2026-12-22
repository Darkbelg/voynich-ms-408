"""Follow-up specified in extension.md, using reading rows exactly as in test.py."""
import sys, random, math
from pathlib import Path
from collections import Counter,defaultdict
D=Path(__file__).resolve().parent
A=D.parents[1]
sys.path.insert(0,str(A/'shelf-study'))
from corpus import load, ok, read, table, sha, slug
assert sha(D/'extension.md')==(D/'extension.sha256').read_text().split()[0]
scans={int(x['order']):x for x in read(A.parent/'index.csv',',')}
rr=load(True)
def g(t):return tuple('G'+x for x in t.split())
B,C,F,E=[g(t) for t in ('5 296 64 75','1 87 3a 296 64 75','1 87 3a 296 296 64 75','1 87 64 75')]
def pool(t):return tuple('G3' if x in ('G3a','G3b','G3u') else x for x in t)
def units(r,rule,pooled):
    return [(pool(r.strict[i:j]) if pooled else r.strict[i:j]) if ok(r,i,j) else () for i,j in (list(r.groups) if rule=='group' else sorted(r.trial))]
def pinfo(r):return dict(local='../../../'+scans[r.s]['file'],yale=scans[r.s]['yale_original_url'])
def examine(rule,pooled):
    c,d=(pool(C),pool(F)) if pooled else (C,F)
    counts=Counter()
    for r in rr:
        if r.k!='line' or r.d not in ('water','stars') or r.s in (85,135,136,139,140,142,153,186):continue
        uu=units(r,rule,pooled)
        gg=list(r.groups) if rule=='group' else sorted(r.trial)
        for i,(l,h) in enumerate(gg):
            if uu[i]!=E:continue
            counts["E"]+=1
            if rule=="group" and not pooled:
                ex=r.at(l,h)
                short.append(dict(scan=r.s,folio=scans[r.s]['yale_label'],row=r.n,first=ex['first'],last=ex['last'],box=ex['box'],prev=slug(uu[i-1]) if i else '',next=slug(uu[i+1]) if i+1<len(uu) else '',**pinfo(r)))
            for j in [i-1,i+1]:
                if j<0 or j>=len(uu) or uu[j] not in (c,d):continue
                if gg[min(i,j)][1]!=gg[max(i,j)][0]:continue
                pair=('C' if uu[j]==c else 'D')
                pair=pair+'E' if j<i else 'E'+pair
                other=[z for z in range(len(uu)-1) if abs(z-min(i,j))>=2 and uu[z]==E and uu[z+1] and uu[z+1] not in (E,d) and gg[z][1]==gg[z+1][0]]
                counts[pair]+=1
                if pair=='DE' and other: counts['double']+=1
                z=r.at(gg[min(i,j)][0],gg[max(i,j)][1])
                events.append(dict(rule=rule,pooled=int(pooled),pair=pair,second_pair=' '.join(str(r.m[gg[n][0]][0]) for n in other),scan=r.s,folio=scans[r.s]['yale_label'],row=r.n,first=z['first'],last=z['last'],marks=z['actual'],box=z['box'],**pinfo(r)))
    return {k:counts[k] for k in ('E','DE','ED','CE','EC','double')}
def shuffle(rule,pooled,tight):
    c,d=(pool(C),pool(F)) if pooled else (C,F)
    blocks=defaultdict(list)
    for r in rr:
        if r.k!='line' or r.d!='water' or r.s in (136,153):continue
        u=units(r,rule,pooled)
        gg=list(r.groups) if rule=='group' else sorted(r.trial)
        for i in range(1,len(u)-1):
            if u[i]!=d or not u[i-1] or not u[i+1]:continue
            if gg[i-1][1]!=gg[i][0] or gg[i][1]!=gg[i+1][0]:continue
            if tight and u[i-1][-2:]!=B[-2:]:continue
            blocks[r.s].append((u[i-1]==B,u[i+1]==c,u[i+1]==d))
            if rule=='group' and not tight:
                z=r.at(gg[i-1][0],gg[i+1][1])
                triplets.append(dict(pooled=int(pooled),scan=r.s,folio=scans[r.s]['yale_label'],row=r.n,first=z['first'],last=z['last'],box=z['box'],prev=slug(u[i-1]),actual=z['actual'],next=slug(u[i+1]),**pinfo(r)))
    # Exact upper tail over the product of scan-specific hypergeometrics.
    probs={0:1.};mean=0
    for s,opts in blocks.items():
        n=len(opts); k=sum(x for x,y,z in opts); t=sum(y for x,y,z in opts)
        mean+=t*k/n
        nxt=Counter()
        for hits in range(max(0,k+t-n),min(k,t)+1):
            pr=math.comb(t,hits)*math.comb(n-t,k-hits)/math.comb(n,k)
            for x,p in probs.items():nxt[x+hits]+=p*pr
        probs=nxt
    assert abs(sum(probs.values())-1)<1e-8
    allopts=sum(blocks.values(),[])
    hits=sum(x and y for x,y,z in allopts)
    return dict(tight=int(tight),all_D=len(allopts),DC=sum(y for x,y,z in allopts),DD=sum(z for x,y,z in allopts),BD=sum(x for x,y,z in allopts),BDC=hits,BDD=sum(x and z for x,y,z in allopts),expected=round(mean,4),tail=round(sum(p for x,p in probs.items() if x>=hits),6))
events=[];triplets=[];short=[]
check=[];ctrl=[]
for rule in ('group','trial'):
    for pooled in (False,True):
        check.append(dict(rule=rule,pooled=int(pooled),**examine(rule,pooled)))
        for tight in (False,True):ctrl.append(dict(rule=rule,pooled=int(pooled),**shuffle(rule,pooled,tight)))
table(D/'extension.tsv',check)
table(D/'condition.tsv',ctrl)
table(D/'triplets.tsv',triplets)
if events:table(D/'extension-hits.tsv',events)

table(D/'short.tsv',short)
