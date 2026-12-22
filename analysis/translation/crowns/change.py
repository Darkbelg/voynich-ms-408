"""Can the openings alternate in predicted environments? No new manuscript assignments."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'nineteen'))
from read import *
from math import comb
from functools import lru_cache
D=Path(__file__).resolve().parent
def put(name,rr,cols=None):save(D/(name+'.tsv'),rr,cols)
avoid={13,88,164,175,178,202}
heads=['G1','G2']
def word(u):return encode(u,'tips')
def side(U,i):return string(word(U[i])) if 0<=i<len(U) else ''
def sites(pp,mode):
    for s,ll in pp.items():
        for l in ll:
            U=list(units([l],mode))
            for i,u in enumerate(U):
                if len(u)<3 or u[0].base not in heads:continue
                a,b=(U[i-n] if i>=n else [] for n in (1,2))
                yield dict(mode=mode,split='outside' if s in avoid else 'first' if s<159 else 'later',kind=u[0].kind,slot=i+1,total=len(U),
                      opening=u[0].base,body=string(word(u[1:])),before2=side(U,i-2),before=side(U,i-1),after=side(U,i+1),
                      preceding=a[-1].strict if a else 'start',ok=int(clean(u)),ok1=int(clean(a)),ok2=int(clean(b)),**location(u))
@lru_cache(None)
def prob(n,k,w):
    return {i:comb(k,i)*comb(n-k,w-i)/comb(n,w) for i in range(max(0,w+k-n),min(w,k)+1)}
def assess(rr,key,choose,success):
    cells=defaultdict(list)
    for r in rr:cells[key(r)].append((choose(r),success(r),r))
    d={0:1.}
    count=meet=0
    expected=0
    scans=set()
    for vals in cells.values():
        n=len(vals)
        w=sum(v for v,_,_ in vals)
        if not w:continue
        k=sum(int(j) for _,j,_ in vals)
        count+=w
        meet+=sum(int(j) for v,j,_ in vals if v)
        scans.update(r['scan'] for v,j,r in vals if v and j)
        expected+=w*k/n
        h=defaultdict(float)
        for i,p in prob(n,k,w).items():
            for j,q in d.items():h[i+j]+=p*q
        d=dict(h)
    p=sum(v for k,v in d.items() if k>=meet)
    return dict(n=count,observed=meet,scans=len(scans),expected=round(expected,4),p=round(p,7),p8=round(min(1,p*8),7))
def one(rr,split,mode):
    rr=[r for r in rr if r['kind']=='line' and r['split']==split and r['ok']]
    bs=defaultdict(set)
    for r in rr:bs[r['body']].add(r['opening'])
    allrows=[r for r in rr if len(bs[r['body']])==2]
    all3=[r for r in allrows if r['slot']>=3 and r['ok1'] and r['ok2']]
    for typ,initial,outcome,same,condition in product(['G87','any'],heads,heads,[0,1],[0,1]):
        pool=[r for r in all3 if (typ=='any' or r['body'].split()[0]==typ) and (not condition or r['before'].split()[0]==initial)]
        def two(r):
            return r['before'].split()[0]==r['before2'].split()[0]==initial and (not same or r['before']==r['before2'])
        ans=assess(pool,lambda r:(r['scan'],r['body']),two,lambda r:r['opening']==outcome)
        yield dict(split=split,mode=mode,body=typ,after=initial,same=same,hold_one=condition,predict=outcome,**ans)
def ends(rr,split,mode):
    pool=[r for r in rr if r['kind']=='line' and r['split']==split and r['ok'] and r['ok1']]
    for typ in ['G87','any']:
        ys=[r for r in pool if typ=='any' or r['body'].split()[0]==typ]
        for col in ['preceding','slot']:
            vals=Counter(r[col] for r in ys)
            for x,n in vals.most_common():
                if n<20:continue
                ans=assess(ys,lambda r:(r['scan'],r['body']),lambda r:r[col]==x,lambda r:r['opening']=='G1')
                yield dict(split=split,mode=mode,body=typ,by=col,value=x,**ans)
def spreads(pp):
    allrows=[];results=[];left=[]
    for mode in ['index','trial']:
        rr=list(sites(pp,mode))
        allrows+=rr
        for split in ['first','later']:
            results.extend(one(rr,split,mode))
            left.extend(ends(rr,split,mode))
    put('openings',allrows)
    put('lists',results)
    put('left',left)
def names(pp):
    dr=plants()
    h=herbal(pp,dr)
    pairs_all=[(a,b,cs) for i,a,b,cs in pairs.compare(h,dr) if 3<=i<=8]
    assert set((a,b) for a,b,cs in pairs_all)=={(a,b) for a,b in combinations(sorted(h),2) if dr[a].get('plant')==dr[b].get('plant') and dr[a].get('plant') not in [None,8]}
    scores=[];hits=[]
    for mode,style,typ in product(['index','trial'],['strict','tips'],['G87','any']):
        forms={k:defaultdict(lambda:defaultdict(list)) for k in h}
        for k,ll in h.items():
            for u in units(ll,mode):
                if not clean(u):continue
                q=encode(u,style)
                if len(q)>=4 and q[0] in heads and (typ=='any' or q[1]=='G87'):forms[k][q[0]][q[1:]].append(u)
                if len(q)>=3 and (typ=='any' or q[0]=='G87'):forms[k]['base'][q].append(u)
        for x,y,cs in pairs_all:
            for a,b in [(x,y)]+cs:
                by=Counter()
                for k,r in [('G1','G2'),('G2','G1'),('G1','base'),('base','G1'),('G2','base'),('base','G2'),('base','base'),('G1','G1'),('G2','G2')]:
                    what='change' if k!=r and 'base' not in (k,r) else 'same' if k==r!='base' else 'alone' if k==r else 'drop'
                    for q in sorted(forms[a][k].keys() & forms[b][r].keys()):
                        by[what]+=1
                        if a==x:
                            hits.append(dict(mode=mode,style=style,starts=typ,target=x+' '+y,relation=what,left=k,right=r,body=string(q),
                                ink_a=' / '.join(map(addr,forms[a][k][q])),ink_b=' / '.join(map(addr,forms[b][r][q]))))
                scores.append(dict(mode=mode,style=style,starts=typ,target=x+' '+y,a=a,b=b,actual=int(a==x),**{key:by[key] for key in ['change','drop','alone','same']}))
    put('botanical',scores);put('bodies',hits)
if __name__=='__main__':
    pp=pages()
    spreads(pp)
    names(pp)
