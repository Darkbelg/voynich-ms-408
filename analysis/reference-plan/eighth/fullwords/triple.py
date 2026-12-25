"""Exploratory extension after choosing the pool example."""
from test import *
import test
rows=[]
for strict in (False,True):
    test.strict=strict
    model=index(g for d in sorted(large)+['stars'] for g in dest[d])
    options=subsets(model)
    for i,w in enumerate((13603301,13603401,13603501)):
        x=byword[w]
        f=mode_seq(x)
        actual=mode_seq(byword[13600504+i])
        opts=[h for h in options[f[:-1]] if h[len(f)-1]!=f[-1]]
        counts=Counter(len(model[h]) for h in opts)
        for h in sorted(opts,key=lambda h:(-len(model[h]),h)):
            n=len(model[h]); rank=1+sum(v for k,v in counts.items() if k>n)
            rows.append(dict(mode='tagged' if strict else 'pooled',ink=x[0].ink,eligible=int(i!=1),rank=rank,tied=counts[n],amount=n,target=int(h==actual),first=addr(model[h][0])))
out('triple',rows)
joint=[]
for strict in (False,True):
    test.strict=strict
    model=index(g for d in sorted(large)+['stars'] for g in dest[d])
    opts=subsets(model)
    a,b,c0=[mode_seq(byword[k])[:-1] for k in (13603301,13603401,13603501)]
    aa={z[len(a):]:z for z in opts[a] if z[len(a)]!='G75'}
    bb={z[len(b):]:z for z in opts[b] if z[len(b)]!='G75'}
    cc={z[len(c0):]:z for z in opts[c0] if z[len(c0)]!='G75'}
    common=set(aa)&set(bb)
    order=lambda h:len(model[aa[h]])*len(model[bb[h]])
    for n,h in enumerate(sorted(common,key=lambda x:(-order(x),x)),1):
        left,right=model[aa[h]],model[bb[h]]
        joint.append(dict(mode='tagged' if strict else 'pooled',place=n,length=len(h),product=order(h),left=len(left),right=len(right),third=len(model[cc[h]]) if h in cc else 0,target=int(h==('G296','G64','G75')),first_left=addr(left[0]),first_right=addr(right[0])))
out('joint',joint)
