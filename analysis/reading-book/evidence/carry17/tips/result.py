from ..base import *
from ...cupnumber.check import align
from itertools import product
from math import comb
from fractions import Fraction
import hashlib,csv
O=OUT/'tips'
def main():
    ps=edition()
    idx={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
    recs=[]
    reports=defaultdict(list)
    for f in sorted(O.glob('set*/[12].tsv')):
        for t in table(f):
            assert None not in t and all(t.values()),(f,t)
            reports[t['area'],f.stem].append(t)
    earlier={t['ink']:t['code'] for t in table(ROOT/'analysis/dictionary/10-review/visual/g3/catalogue.tsv')}
    for t in table(O/'index.tsv'):
        r,i=idx[int(t['tip'])]
        u=r.sites[i:i+4]
        z=dict(t,old=earlier.get(t['tip'],''),third=i*3//len(r.sites),tip_x=u[0].box[0],opening=int(t['length'])-4)
        d=list(map(int,t['gaps'].split()))
        z['strict']=int(min(d[0],d[-1])>=15 and max(d[1:-1])<15)
        for k in ('1','2'):
            raw=reports[t['area'],k]
            assert raw,t['area']
            m,extra=align(u,raw)
            # At 154010008 the preceding low ring enters the crop beneath the tall left return.
            if t['tip']=='154010008':
                assert raw[0]['x']=='830' and raw[1]['x']=='838'
                m,extra=align(u,raw[1:])
                extra.insert(0,raw[0])
            z['tip'+k]=m.get(0,{}).get('reading','')
            z['x'+k]=m.get(0,{}).get('x','')
            z['tail'+k]=' '.join(m.get(j,{}).get('reading','?') for j in (1,2,3))
            z['extra'+k]=' '.join(e['reading'] for e in extra)
        z['clear']=int(z['tip1']==z['tip2'] and z['tip1'] in ('G3a','G3b'))
        z['same_tail']=int(z['tail1']==z['tail2']=='G296 G64 G75')
        recs.append(z)
    write(O/'observations.tsv',recs)
    print(len(recs),Counter((t['tip1'],t['tip2']) for t in recs))
    out=[]
    comparisons=[]
    for name,p in [('all',lambda t:1),('new',lambda t:not t['old']),('strict',lambda t:t['strict']),('tail',lambda t:t['same_tail']),('combined',lambda t:t['same_tail'] and t['strict'] and not t['old'])]:
        total=Counter({0:1})
        expected=observed=0
        allpairs=[]
        for scan,g in groupby(recs,key=lambda t:t['scan']):
            groups=[[t for t in g0 if t['clear'] and p(t) and t['opening']==n] for g0 in [list(g)] for n in (0,1,2)]
            hits=[sum(t['tip1']=='G3a' for t in gg) for gg in groups]
            out.append(dict(sample=name,scan=scan,**{label+str(i):v for label,vs in [('free',hits),('n',map(len,groups))] for i,v in enumerate(vs)}))
            if scan=='142':continue
            u,v=groups[1:]
            if not u or not v:continue
            allpairs+=list(product(v,u))
            n=len(u)+len(v)
            k=sum(hits[1:])
            expected+=k*len(v)/n
            observed+=hits[2]
            law=Counter()
            for h in range(len(v)+1):
                if 0<=k-h<=len(u):
                    for j,times in total.items():law[j+h]+=times*comb(len(v),h)*comb(len(u),k-h)
            total=law
        print(name,observed,round(expected,3),round(sum(v for j,v in total.items() if j>=observed)/total.total(),6))
        for keys in [(),('left',),('right',),('third',),('left','right'),('left','right','third')]:
            pairs=[(x,y) for x,y in allpairs if all(x[k]==y[k] for k in keys)]
            count=Counter((y['tip1']>x['tip1'])-(y['tip1']<x['tip1']) for x,y in pairs)
            print(keys,len(pairs),count[1],count[-1])
            comparisons.append(dict(sample=name,matching=' '.join(keys) or 'any',pairs=len(pairs),favours=count[1],opposes=count[-1],tie=count[0]))
    write(O/'scores.tsv',out)
    write(O/'paired.tsv',comparisons)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if t['order'] not in {a['scan'] for a in recs}:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    write(O/'sources.tsv',sources)
if __name__=='__main__':main()
