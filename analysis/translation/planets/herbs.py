"""Plant predictions for the historical Seven Herbs. Keep caption and shared text apart."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'venus'))
from near import targets,amended
from common import *
D=Path(__file__).resolve().parent
PLAN='Saturn Sun Moon Mars Mercury Jupiter Venus'.split()
plants7={'Mars':['H047'],'Mercury':['F150','F173'],'Jupiter':['H072','F203'],'Venus':['H004','H040']}
minor=['F001','F031','F238','F154']
piles=['G87 G64 G75','G13.2 G87 G64 G75','G64 G13.2 G87 G64 G75','G64 G13.2 G64 G13.2 G87 G64 G75']
def details():
    h,t,bands,L=data()
    pp=pages()
    panels={r['context']:r for r in rows(HERE/'contexts.tsv')}
    draws={r['id']:r for r in rows(HERE/'drawings.tsv')}
    def extract(s,word):
        subset=set(map(int,word.split()))
        return select(pp[int(s)],lambda m:m.word in subset)
    small={}
    for r in rows(HERE/'labels/register.tsv'):
        if r['words']:small[r['id']]=extract(r['scan'],r['words'])
    use={k:h[k] for k in ('H004','H040','H047','H072','H132')}
    for k in ['F150','F173','F203','F154']:
        p=panels[draws[k]['context']]
        use[k]=[l for l in extract(p['scan'],p['words']) if l[0].kind=='line']
    use.update({'label'+k:small[k] for k in ['F001','F031','F238','F173']})
    paras=defaultdict(list)
    for field,who,ll,*_ in targets(L,bands):
        if field=='paragraph':
            for l in ll:paras[who(l[0])].append(l)
    assert all(len(paras[p])>=2 for p in P)
    return use,small,L,paras
def form(u,strict,expand):
    return (stretch if expand else seq)(u,strict)
def occur(ll,queries,strict,expand):
    size=sorted(set(map(len,queries)))
    for l in ll:
        v=[(c,i) for i,m in enumerate(l) for c in form([m],strict,expand)]
        z=tuple(x for x,_ in v)
        for i in range(len(v)):
            for n in size:
                if i+n>len(v):break
                w=z[i:i+n]
                if w not in queries:continue
                a,b=v[i][1],v[i+n-1][1]
                u=l[a:b+1]
                if clean(u):yield w,u,i,int(a==0),int(b==len(l)-1),int(i==0 and i+n==len(v))
def main():
    use,small,L,paras=details()
    tests=[];ink=[];summary=[];charts=[];plots=[];nearby=[];controls=[];specific=[]
    for strict,expand,fix in product([1,0],[0,1],[0,1]):
        meta=dict(strict=strict,expanded=expand,alternative=fix)
        W={key:form(amended(u) if fix else u,strict,expand) for key,u in L.items()}
        for mode in ['labels','index','trial']:
            Q=defaultdict(set)
            if mode=='labels':
                for (s,p),w in W.items():Q[s,p].add(w)
            else:
                for p in PLAN:
                    for u in units(paras[p],mode):
                        if len(u)>=3 and clean(u):Q[121,p].add(form(u,strict,expand))
            allq=set.union(*Q.values())
            filled=defaultdict(set)
            for k,ll in use.items():
                for w,u,i,start,stop,entire in occur(ll,allq,strict,expand):
                    if entire or k!='labelF173':filled[k].add(w)
                    ink.append(dict(**meta,source=mode,context=k,query=string(w),full_row=entire,offset=i,**location(u)))
            if mode=='labels':
                for k,ll in small.items():
                    for w,u,i,start,stop,entire in occur(ll,allq,strict,expand):
                        origins=string(str(s)+'/'+p for (s,p),v in W.items() if w==v)
                        nearby.append(dict(**meta,caption=k,sky=origins,query=string(w),full_row=entire,offset=i,**location(u)))
                for k in minor:
                    a=k if k=='F154' else 'label'+k
                    for (s,p),w in W.items():
                        specific.append(dict(**meta,context=k,source=s,sky=p,query=string(w),hit=int(w in filled[a])))
            for scope in ('caption','panel'):
                # Keep the actual caption as well as running text when panel-wide.
                context=dict(filled)
                context['F173']=filled['labelF173']|(filled['F173'] if scope=='panel' else set())
                data1=defaultdict(set)
                for (s,p),patterns in Q.items():
                    for plant,ks in plants7.items():
                        shared=patterns.intersection(*(context.get(k,set()) for k in ks))
                        if shared:data1[s,p].add(plant)
                        tests.append(dict(**meta,source=mode,scope=scope,chart=s,label=p,plant=plant,
                            matched=string(k for k in ks if patterns&context.get(k,set())),required=string(ks),
                            count=len(shared),terms='|'.join(sorted(map(string,shared)))))
                for choice in ([121,130,0] if mode=='labels' else [121]):
                    def score(assignment):
                        return [a for p,a in zip(PLAN,assignment) if any(a in data1[s,p] for s in ([choice] if choice else [121,130]))]
                    obs=score(PLAN)
                    for n in (3,4):
                        vals=Counter(sum(v!='Jupiter' or n==4 for v in score(q)) for q in permutations(PLAN))
                        primary=sum(v!='Jupiter' or n==4 for v in obs)
                        summary.append(dict(**meta,source=mode,scope=scope,chart=choice,plausible=n,score=primary,
                           hits=string(v for v in obs if v!='Jupiter' or n==4),trials=sum(vals.values()),
                           ge=sum(j for v,j in vals.items() if v>=primary),maximum=max(vals),histogram=string(str(k)+'/'+str(v) for k,v in sorted(vals.items()))))
                    if choice:
                        order1=sorted(PLAN,key=lambda p:L[choice,p][0].seg)
                        for j,step in product(range(7),[1,-1]):
                            a={order1[(j+step*i)%7]:v for i,v in enumerate(PLAN)}
                            obs1=score([a[p] for p in PLAN])
                            charts.append(dict(**meta,source=mode,scope=scope,chart=choice,first=order1[j],step=step,hits=string(obs1),
                                count=len(obs1),saturn=a['Jupiter'],asphodel=int(choice==130 and a['Jupiter']=='Saturn')))
        for query in piles:
            if expand:continue
            w=tuple(g.split('.')[0] if not strict else g for g in query.split())
            for k,ll in {**use,**paras}.items():
                found=list(occur(ll,{w},strict,False))
                plots.append(dict(**meta,query=string(w),context=k,windows=len(found),ink='|'.join(addr(u) for _,u,*_ in found)))
        if expand or fix:continue
        for mode in ('index','trial'):
            A={k:keys(ll,mode,strict) for k,ll in {**use,**paras}.items()}
            both=A['H004']&A['H040']&A['H047']
            for a,b in combinations(PLAN,2):
                u=both&A[a]&A[b]
                controls.append(dict(strict=strict,mode=mode,a=a,b=b,shared=len(both),paragraphs=len(A[a]&A[b]),
                   all_five=len(u),terms='|'.join(sorted(map(string,u))),
                   on_both_bath=len(both&A['H072']&A['H132']),plants='|'.join(sorted(map(string,both)))))
    for f,items in [('tests',tests),('ink',ink),('summary',summary),('orders',charts),('complaint',plots),('captions',nearby),('control',controls),('open',specific)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()
