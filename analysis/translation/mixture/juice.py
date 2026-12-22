"""Plantain and juice as a fixed pair. The index and trial divisions are different tests."""
from captions import *
from math import comb
Y=('G2','G87','G54')
a,b=forms['plantain'],forms['plantain_short']
def check_pairs(pp):
    detail=[]; null=[]
    for mode in ('index','trial','raw'):
        freq=Counter();seen=Counter();expected=Counter();edges=Counter()
        for scan,ll in pp.items():
            for l in ll:
                if not l or l[0].kind!='line':continue
                if mode=='raw':
                    for i in range(len(l)):
                        for q in (a,b):
                            for s,t in ((q,Y),(Y,q)):
                                m=i+len(s);mm=l[i:m+len(t)]
                                if seq(mm)==s+t and all(c.certain for c in mm):
                                    detail.append(dict(mode=mode,scan=scan,line=l[0].line,first=' '.join(s),second=' '.join(t),left=i,right=len(l)-i-len(mm),
                                        full=int(mm[0].before and mm[-1].after),ink=addr(mm),box=boxes(mm)))
                    continue
                us=list(units([l],mode))
                z=[seq(u) if all(m.certain for m in u) else () for u in us]
                n=len(z)
                for i,p in enumerate(z):
                    if len(p)==3 or p==a:freq[p]+=1
                    if p in (a,b,Y):
                        edges[mode,p,'first']+=i==0
                        edges[mode,p,'last']+=i==n-1
                    if i and Y in (z[i-1],p):
                        v=z[i-1]
                        seen[v,p]+=1
                        if v in (a,b) or p in (a,b):
                            u=us[i-1]+us[i]
                            detail.append(dict(mode=mode,scan=scan,line=l[0].line,first=' '.join(v),second=' '.join(p),left=i-1,right=n-i-1,
                                full=1,ink=addr(u),box=boxes(u)))
                if Y not in z or n<2:continue
                ct=Counter(z);mid=Counter(z[1:-1]);d=n-2
                for p in set(z)|{a,b}:
                    if p==Y or len(p)!=3 and p!=a:continue
                    for s,t in ((p,Y),(Y,p)):
                        expected[s,t]+=ct[s]*ct[t]/n
                        if not d:expected[s,t,1]+=int(z==[s,t])
                        else:expected[s,t,1]+=((z[0]==s)*mid[t]+mid[s]*(z[-1]==t)+mid[s]*mid[t])/d
        for p,n in freq.most_common():
            if p==Y:continue
            for s,t in ((p,Y),(Y,p)):
                null.append(dict(mode=mode,other=' '.join(p),count=n,juice=freq[Y],juice_first=int(s==Y),adjacent=seen[s,t],expected=round(expected[s,t],3),
                    fixed_edges=round(expected[s,t,1],3),start=edges[mode,p,'first'] if p in (a,b) else '',end=edges[mode,p,'last'] if p in (a,b) else '',
                    juice_starts=edges[mode,Y,'first'],juice_ends=edges[mode,Y,'last']))
    output('juice-pairs',detail)
    output('juice-control',null)
def probability(tables,observed):
    pmf=Counter({0:1.})
    for n,h,f in tables:
        new=Counter()
        for v in range(min(h,f)+1):
            p=comb(h,v)*comb(n-h,f-v)/comb(n,f)
            for x,u in pmf.items():new[x+v]+=p*u
        pmf=new
    return sum(v for i,v in pmf.items() if i>=observed)
def properties(pp):
    d=plants();h=herbal(pp,d)
    groups=defaultdict(list)
    for k in ('H010','H121','H009','H037','H040','H091','H122'):
        groups[str(d[k]['plant'])].append(k)
    src=list(rows(HERE/'strata.tsv'))
    samples={'initial':[([r['id']],r['plant'],r['stratum']) for r in src],
             'reserve':[(v,k,'all') for k,v in groups.items()]}
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    outcomes=[];details=[];nearby=[]
    for mode in ('index','trial'):
        occ=defaultdict(list)
        for k,ll in h.items():
            for l in ll:
                if not l or l[0].kind!='line':continue
                us=list(units([l],mode))
                for i,u in enumerate(us):
                    if not all(m.certain for m in u):continue
                    if seq(u)==Y:occ[k].append(addr(u))
                    if seq(u) in (a,b) and k in h_context():
                        x=us[i-1] if i else []
                        y=us[i+1] if i<len(us)-1 else []
                        nearby.append(dict(mode=mode,page=k,tag='long' if seq(u)==a else 'short',ink=addr(u),box=boxes(u),
                                preceding=' '.join(seq(x)),following=' '.join(seq(y)),previous=addr(x),next=addr(y)))
        for sample,sites in samples.items():
            for topic in ('juice','powder','oil','water','cook','drink'):
                data=[]
                for ks,num,group in sites:
                    act=props[topic][num]=='attested'
                    spots=[s for k in ks for s in occ[k]]
                    data.append((group,act,bool(spots)))
                    details.append(dict(mode=mode,sample=sample,topic=topic,contexts=' '.join(ks),plant=num,source_tag=props[topic][num],hits=len(spots),ink=' / '.join(spots)))
                tags=sum(a1 for g,a1,y in data);hz=sum(y for g,a1,y in data if a1)
                other=sum(y for g,a1,y in data if not a1)
                counts=[]
                for key in sorted({g for g,_,_ in data}):
                    pairs=[(u,v) for g,u,v in data if g==key]
                    counts.append((len(pairs),sum(u for u,v in pairs),sum(v for u,v in pairs)))
                outcomes.append(dict(mode=mode,sample=sample,topic=topic,hit=hz,tagged=tags,other_hit=other,other=len(data)-tags,tail=round(probability(counts,hz),6)))
    output('juice-history',outcomes)
    output('juice-detail',details)
    output('juice-neighbours',nearby)
if __name__=='__main__':
    pp=pages()
    check_pairs(pp)
    properties(pp)
