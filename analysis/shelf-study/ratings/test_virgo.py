"""Look for echoed head and outcome terms, then check independent line domains."""
from test_pairs import OUT, load, table, key, location, order, emblem, defaultdict, Counter, slug
from itertools import combinations

def distance(a,b):
    if len(a)!=len(b):return 50
    if a.count('?')+b.count('?')>1:return 50
    return sum(x!=y or x=='?' for x,y in zip(a,b))

def echoes(r,strict):
    cuts=list(r.groups)
    forms=key(r,strict)
    for i,(j,k) in enumerate(cuts):
        if not 2<=k-j<=8:continue
        for jump in range(1,5):
            n=i+jump
            if n>=len(cuts) and r.k!='ring':break
            u,v=cuts[n%len(cuts)]
            d=distance(forms[j:k],forms[u:v])
            if d<=1:
                yield i,jump,j,k,u,v,d,forms[j:k],forms[u:v]

def table_for(rr,strict):
    seen=defaultdict(Counter)
    pairs=defaultdict(Counter)
    for r in rr:
        if r.k!='line':continue
        data=key(r,strict)
        for j,k in r.groups:
            if '?' not in data[j:k]:seen[data[j:k]][r.d]+=1
        for _,gap,_,_,_,_,d,term,_ in echoes(r,strict):
            if d==0 and gap>1:pairs[term][r.d]+=1
    for r in rr:
        if r.k!='ring' or r.d!='zodiac':continue
        groups=list(r.groups)
        data=key(r,strict)
        for i,jump,j,k,u,v,err,T,U in echoes(r,strict):
            if '?' in T:T=U
            # Find a distinct earlier term recurring near the echo.
            # Both occurrences precede both outcome terms in a single turn.
            possible=[]
            for d2 in range(1,min(7,len(groups)-jump-1)):
                for d1 in range(d2+1,len(groups)-jump):
                    j1,k1=groups[(i-d1)%len(groups)]
                    j2,k2=groups[(i-d2)%len(groups)]
                    v1,v2=data[j1:k1],data[j2:k2]
                    if not 2<=len(v1)<=8 or T in (v1,v2) or U in (v1,v2):continue
                    if distance(v1,v2)+err<=1:
                        possible.append((distance(v1,v2),d2,d1,j1,k1,j2,k2))
            row=dict(mode='variants' if strict else 'base',name=emblem(r),gap=jump-1,
                     outcome_cost=err,head_cost=min(possible)[0] if possible else '',
                     outcome_wrap=int(j>u),
                     outcome_trial=int((j,k) in r.trial and (u,v) in r.trial),
                     **location(r,j,k-j),**{'echo_'+k:v for k,v in location(r,u,v-u).items()})
            if possible:
                _,d2,d1,j1,k1,j2,k2=min(possible)
                for prefix,start,end in [('head1_',j1,k1),('head2_',j2,k2)]:
                    row.update({prefix+a:b for a,b in location(r,start,end-start).items()})
            for domain in ['water','herbal','stars','ingredient']:
                row[domain+'_runs']=seen[T][domain]
                row[domain+'_pairs']=pairs[T][domain]
            yield row

if __name__=='__main__':
    rr=load(True)
    rows=[x for strict in (True,False) for x in table_for(rr,strict)]
    table(OUT/'echoes.tsv',rows,list(dict.fromkeys(k for row in rows for k in row)))
    table(OUT/'echo-summary.tsv',[
        dict(mode=mode,name=name,budget=n,min_gap=gap,echoes=len(z),
        with_head=sum(x['head_cost']!='' and x['head_cost']+x['outcome_cost']<=n for x in z),
        with_head_water=sum(x['head_cost']!='' and x['head_cost']+x['outcome_cost']<=n and x['water_pairs']>0 for x in z))
        for mode in ('variants','base') for name in order for n in (0,1) for gap in (1,0)
        for z in [[x for x in rows if x['mode']==mode and x['gap']>=gap and x['name']==name and x['outcome_cost']<=n]]
    ])
