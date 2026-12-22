"""Summarise holdout and demonstrate rotations on local photographs."""
from dial import *
from random import Random
def rotate_test(rings,key):
    vals=[]
    for g in rings.values():
        vals.append([stats([(r['relative'],g[(i+j)%len(g)][key]) for i,r in enumerate(g) if g[(i+j)%len(g)][key]]) for j in range(len(g))])
    values=[rho(*map(sum,zip(*t))) for t in itertools.product(*vals)]
    return len(values),sum(v>=values[0]-1e-10 for v in values)
train=measure(rings130())
out=[];sample=[]
for key in ['n','inks']:
    beta=fit(train,key)['slope']
    for who in ['mid','a','b']:
        for rule in [False,True]:
            gs=measure(rings73(who,rule));model=fit(gs,key,beta);a,b=totals(ranks(gs,key));n,count=rotate_test(gs,key)
            out.append(dict(metric=key,heads=who,one_per_slot=int(rule),wins=a,including_reverse=b,**model,rotations=n,as_high=count))
save('transfer.tsv',out)
# Conditional on the manuscript order, in each ring, how often are these ranks expected?
for k in ('n','inks'):
    for sample in [train,measure(rings73())]:
        print(k,'expectation',sum(1/len(g) for g in sample.values()),'unique wins',totals(ranks(sample,k)))
# Sensitivity to moving the measured head alone under the one-per-position convention.
rng=Random(408);base=rings73(force=True)
for pi,g in base.items():
    w=0
    for _ in range(1000):
        tmp=[((x+rng.uniform(-5,5),y+rng.uniform(-5,5)),seq) for (x,y),seq in g]
        a=measure({pi:tmp})
        f,b=scores(a[pi])
        w+=int(f[0]>max(f[1:])+1e-9)
    print(pi,w)
pans=[]
for (p,s),g in {**train,**measure(rings73())}.items():
    row=dict(p=p,ring=s,scan=130 if p<=4 else p+128,name=names[p],folio=folios[p],center=centres[p],data=g)
    if p==6 and s=='inner':row['alternate']=measure(base)[p,s]
    pans.append(row)
ids={ref:inv[ref]['inks'].split()[0] for t in pans for r in t['data'] for ref in r['refs'].split()[1:]}
(d/'data.js').write_text('const wheels='+json.dumps(pans,ensure_ascii=False,indent=1)+'\nconst moreInk='+json.dumps(ids)+'\n')
