"""Exploratory searches beyond the frozen comparison."""
from test import *

def continuous(rows,mode):
    # Every span >=16 with <=1 discrepancy contains an exact eight-position seed.
    seeds=defaultdict(list)
    seq=[]
    for a,r in enumerate(rows):
        t=tuple(u if ok(r,i,i+1) else None for i,u in enumerate(getattr(r,mode)))
        seq.append(t)
        for i in range(len(t)-7):
            if None not in t[i:i+8]: seeds[t[i:i+8]].append((a,i))
    result=set()
    for hits in seeds.values():
        for (a,i),(b,j) in itertools.combinations(hits,2):
            if rows[a].s==rows[b].s:continue
            u,v=seq[a],seq[b]
            left,right=-min(i,j),min(len(u)-i,len(v)-j)
            def same(d):return u[i+d] is not None and u[i+d]==v[j+d]
            if left and same(-1):continue
            e=8
            while e<right and same(e):e+=1
            if e>=16:result.add((a,i,b,j,e,-1))
            if left:
                offset=-1
                while offset>left and same(offset-1):offset-=1
                if e-offset>=16:result.add((a,i+offset,b,j+offset,e-offset,-1-offset))
            if e<right:
                end=e+1
                while end<right and same(end):end+=1
                if end>=16:result.add((a,i,b,j,end,e))
    out=[]
    for a,i,b,j,n,d in sorted(result,key=lambda w:(-w[4],w)):
        r,t=rows[a],rows[b]
        kind='exact' if d<0 else 'open' if None in [seq[a][i+d],seq[b][j+d]] else 'changed'
        pair='-'.join(sorted(('plant' if z.d in BOT else z.d) if z.k=='line' else z.k for z in [r,t]))
        out.append(dict(pair=pair,kind=kind,length=n,changed_offset=d,
             transfer=int(eligible(r,True) and eligible(t,False) or eligible(t,True) and eligible(r,False)),
             first=locus(r,i,i+n),second=locus(t,j,j+n)))
    table(HERE/('continuous-'+mode+'.tsv'),out)
    print(mode,'continuous',Counter((q['kind'],q['pair']) for q in out))
    for k in ['exact','changed','open']:
        for transfer in [False,True]:
            y=[q for q in out if q['kind']==k and (not transfer or q['transfer'])]
            print(k,'transfer only' if transfer else 'all',len(y),y[:1])
def substitutions(rows):
    S,W=lines(rows,'strict')
    F=frames(S,W)
    # Index right and left pairs to avoid enumerating every possible sign.
    left=defaultdict(list);right=defaultdict(list)
    for k,v in F.items():
        fit=[(s,g) for s,g in v if eligible(s[0][0],True)]
        if fit:
            left[k[:2]].append((k,fit));right[k[2:]].append((k,fit))
    out=[]
    for k,v in F.items():
        reserve=[(s,g) for s,g in v if eligible(s[0][0],False)]
        if not reserve:continue
        for other,fit in left.get(k[:2],[])+right.get(k[2:],[]):
            if any(len(W[x])!=len(W[y]) for x,y in zip(k,other)):continue
            pos=[(i,j) for i,(x,y) in enumerate(zip(k,other)) for j,(u,vv) in enumerate(zip(W[x],W[y])) if u!=vv]
            if len(pos)!=1:continue
            for (s,g),(u,h) in itertools.product(fit,reserve):
                out.append(dict(signs=sum(len(W[x]) for x in k),which_anchor=pos[0][0]+1,offset=pos[0][1],gap1=len(g),gap2=len(h),first=span(s),second=span(u)))
    print('one change',len(out))
    if out:table(HERE/'one-change.tsv',sorted(out,key=lambda q:-q['signs']))
if __name__=='__main__':
    rows=load(True)
    substitutions(rows)
    for mode in ('strict','base'):continuous(rows,mode)
