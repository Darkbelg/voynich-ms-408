"""Test the three ingredients in the Breslau powder in the order of the text."""
from chain import *
A,B,C='178/2','180/1','H132'
def sample(pp):
    ll={k:[l for l in v if l[0].kind=='line'] for k,v in herbal(pp,plants()).items() if k not in ('H050','H078','H082','H087','H119')}
    for r in rows(HERE/'contexts.tsv'):
        if not r['drawings'].startswith('F'):continue
        ww=set(map(int,r['words'].split()))
        ll[r['context']]=select(pp[int(r['scan'])],lambda m:m.word in ww and m.kind=='line')
    return ll
def main():
    pp=pages()
    h=sample(pp)
    stars={}
    for s in rows(HERE.parent/'sentences/intervals.tsv'):
        if s['rule']!='excess':continue
        stars[s['scan']+'-'+s['start']]=[l for l in pp[int(s['scan'])] if l[0].kind=='line' and int(s['start'])<=l[0].line<=int(s['end'])]
    print('intervals',len(stars),sum(map(len,stars.values())))
    control=[];detail=[];ivy=[];sizes=[];ivyCount=[]
    for mode in ('index','trial'):
        raw={k:[u for u in units(ll,mode) if clean(u) and len(u)>=3] for k,ll in h.items()}
        def similar(a,n):
            return sorted((k for k in h if k not in (A,B,C) and k.startswith('H')==a.startswith('H') and raw[k]),
                key=lambda k:(abs(len(raw[k])-len(raw[a])),k))[:n]
        tests=list(permutations((A,B,C)))
        rest=[(a,b,c) for a,b,c in product(similar(A,6),similar(B,6),similar(C,25)) if a!=b]
        for k in (A,B,C):
            for x in [k]+similar(k,25 if k==C else 6):
                sizes.append(dict(mode=mode,anchor=k,place=x,units=len(raw[x])))
        for style in styles:
            meta=dict(mode=mode,style=style)
            vocab=defaultdict(set)
            for k,us in raw.items():
                for u in us:vocab[encode(u,style)].add(k)
            results=defaultdict(Counter)
            for key,ll in stars.items():
                group=list(units(ll,mode))
                z=[encode(u,style) if clean(u) else () for u in group]
                def check(i,j,k,kind,lead):
                    indices=(i,j,k)
                    names=tuple(z[a] for a in indices)
                    if len(set(names))<3 or any(len(group[a])<3 for a in indices) or not all(names):return
                    if not all(z[lead:k+1]):return
                    choices=[vocab[w] for w in names]
                    opts=[v.difference(*[u for d,u in enumerate(choices) if d!=t]) for t,v in enumerate(choices)]
                    if not all(opts):return
                    single=group[lead][0].line==group[k][-1].line
                    for a,b,c in product(*opts):
                        order=(a,b,c)
                        if order not in tests and (a.startswith('H') or b.startswith('H') or not c.startswith('H')):continue
                        results[kind,'star'][order]+=1
                        if single:results[kind,'row'][order]+=1
                        if order in tests:
                            detail.append(dict(**meta,kind=kind,single=int(single),order=string(order),star=key,
                              groups=' | '.join(string(x) for x in z[lead:k+1]),ink=addr(sum(group[lead:k+1],[])),
                              boxes=' | '.join(boxes(u) for u in group[lead:k+1]),
                              sites=' | '.join(addr(next(u for u in raw[p] if encode(u,style)==w)) for p,w in zip(order,names))))
                for i in range(len(group)-2):
                    for connector in (0,1):
                        j=i+1;k=i+2+connector
                        if k>=len(z):continue
                        suffix='-link' if connector else ''
                        check(i,j,k,'names'+suffix,i)
                        if z[i] and z[j] and z[k]:
                            if z[i][0]==z[j][0]==z[k][0]:check(i,j,k,'initial'+suffix,i)
                            if z[i][-1]==z[j][-1]==z[k][-1]:check(i,j,k,'final'+suffix,i)
                        j=i+2;k=i+4+connector
                        if i and k<len(z) and z[i-1]==z[j-1]==z[k-1]:check(i,j,k,'separate'+suffix,i-1)
            for a,b in product(('names','initial','final','separate'),('','-link')):
                for where in ('row','star'):
                    count=results[a+b,where]
                    vals=[count[o] for o in rest]
                    for order in tests:
                        n=count[order]
                        control.append(dict(**meta,scope=where,kind=a+b,order=string(order),target=int(order==tests[0]),hits=n,
                          ge=sum(v>=n for v in vals),positive=sum(v>0 for v in vals),controls=len(vals),high=max(vals)))
            if style!='strict':continue
            ivy0=tuple('G64 G57 G8 G63'.split());end=tuple('G2 G87 G64 G75'.split());last=('G4','G75')
            words={'first':(ivy0,), 'front':(ivy0,end), 'full':(ivy0,end,last),'end':(end,last),'tall':(('G3',)+end,last),
                   'ending':(end,), 'closing':(last,),'other':(('G1','G87','G3','G75'),),
                   'common':(('G64','G57','G63'),)}
            for term,v in words.items():
                loci=set();initial=set();nums=Counter()
                for s,ll in pp.items():
                    for l in ll:
                        us=list(units([l],mode))
                        z=[seq(u) if clean(u) else () for u in us]
                        for i,q in enumerate(z):
                            if q!=v[0] or tuple(z[i:i+len(v)])!=v:continue
                            u=sum(us[i:i+len(v)],[])
                            nums[s]+=1
                            if term in ('front','end','tall','full') or s in (23,102,172,179):
                                ivy.append(dict(mode=mode,term=term,**location(u)))
                for k,ll in h.items():
                    for t,l in enumerate(ll):
                        if not nums[l[0].scan]:continue
                        z=[seq(u) if clean(u) else () for u in units([l],mode)]
                        if any(tuple(z[i:i+len(v)])==v for i in range(len(z))):
                            loci.add(k)
                            if not t:initial.add(k)
                ivyCount.append(dict(mode=mode,term=term,total=sum(nums.values()),herbs=sum(k.startswith('H') for k in loci),
                                    panels=sum(not k.startswith('H') for k in loci),first=string(sorted(initial)),all=string(sorted(loci))))
    savefile('powder',control);savefile('powder-lengths',sizes);savefile('ivy',ivy);savefile('ivy-sites',ivyCount)
    savefile('powder-sites',detail,'mode style kind single order star groups ink boxes sites'.split())
if __name__=='__main__':main()
