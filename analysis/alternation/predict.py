"""Fit once per segmentation rule. Each test scan remains out of fitting."""
from corpus import *
from itertools import product
from statistics import mean

METHODS=['constant','placement','count','link','both']
SAMPLES=[s for s in SECTIONS if s not in ('fit','example')]
def group(ds,key):
    result=defaultdict(list)
    for d in ds:result[key(d)].append(d)
    return result
def eligible(d):
    return d['code'] in ('G7','G3') and d['known']=='1' and 1<=int(d['cups'])<=4
def y(d):return int(d['code']=='G7')
def score(ds):
    training=[d for d in ds if d['sample']=='fit']
    rate=(sum(map(y,training))+.5)/(len(training)+1)
    def keys(d):
        loc=d['zone'],d['initial'],d['expanded']
        return loc,loc+(d['cups'],),loc+(d['linked'],),loc+(d['cups'],d['linked'])
    tables=[defaultdict(Counter) for _ in range(4)]
    for d in training:
        for t,k in zip(tables,keys(d)):t[k][y(d)]+=1
    for d in ds:
        if d['sample'] in SAMPLES:
            p=[rate]
            for t,k in zip(tables,keys(d)):
                parent=p[0] if len(p)==1 else p[1] if len(p)<4 else (p[2]+p[3])/2
                p.append((t[k][1]+10*parent)/(sum(t[k].values())+10))
            yield dict(**d,**dict(zip(METHODS,p)))
def loss(d,m):return (d[m]-y(d))**2
def logloss(d,m):return -math.log(d[m] if y(d) else 1-d[m])
def evaluate(ds,policy,faces):
    for sample in SAMPLES:
        data=[d for d in ds if d['sample']==sample]
        pairs=[]
        for row in group(data,lambda d:(d['scan'],d['row'])).values():
            pairs.extend(product([a for a in row if y(a)],[a for a in row if not y(a)]))
        for m in METHODS:
            yield dict(policy=policy,sample=sample,method=m,n=len(data),G7=sum(map(y,data)),
                scans=len(set(d['scan'] for d in data)),leaves=leaves([d['scan'] for d in data]),
                mse=round(mean(loss(d,m) for d in data),6),logloss=round(mean(logloss(d,m) for d in data),6),
                comparisons=len(pairs),order=round(mean(.5 if a[m]==b[m] else float(a[m]>b[m]) for a,b in pairs),5) if pairs else '')
        for scan,rows in group(data,lambda d:d['scan']).items():
            faces.append(dict(policy=policy,sample=sample,scan=scan,folio=rows[0]['folio'],n=len(rows),G7=sum(map(y,rows)),
                         **{m:mean(loss(d,m) for d in rows) for m in METHODS}))
def match(ds,policy,rule):
    def key(d):
        k=d['scan'],d['row'],d['zone']
        if rule in ('after','before','both'):
            if rule!='before': k+=(d['after'],)
            if rule!='after': k+=(d['before'],)
        return k
    for rows in group(ds,key).values():
        for axis,fixed in [('link','2'),('link','3'),('count','1'),('count','0')]:
            left=[];right=[]
            for d in rows:
                if d['cups'] not in ('2','3'):continue
                if rule=='plain' and '^' in d['pattern']:continue
                if rule=='unshared' and d['shared']=='1':continue
                if rule=='internal' and d['initial']=='1':continue
                if axis=='link' and d['cups']==fixed:
                    (left if d['linked']=='1' else right).append(d)
                if axis=='count' and d['linked']==fixed:
                    (left if d['cups']=='3' else right).append(d)
            pending=[(abs(int(a['x'])-int(b['x'])),int(a['place']),int(b['place']),a,b) for a,b in product(left,right)]
            seen=set()
            for dist,i,j,a,b in sorted(pending):
                if i in seen or j in seen:continue
                seen.update([i,j])
                yield dict(policy=policy,rule=rule,sample=a['sample'],axis=axis,fixed=fixed,scan=a['scan'],folio=a['folio'],
                           row=a['row'],zone=a['zone'],distance=dist,direction=y(a)-y(b),
                           **{name+'_'+k:d[k] for name,d in [('a',a),('b',b)] for k in ('ink','part','code','x','y','pattern','before','after')})
def summarize(pairs):
    for k,ps in group(pairs,lambda d:tuple(d[j] for j in ('policy','rule','sample','axis','fixed'))).items():
        policy,rule,sample,axis,fixed=k
        cnt=Counter(d['direction'] for d in ps)
        diff=Counter()
        for d in ps:diff[d['scan']]+=d['direction']
        yield dict(policy=policy,rule=rule,sample=sample,axis=axis,fixed=fixed,pairs=len(ps),same=cnt[0],
                   forward=cnt[1],reverse=cnt[-1],positive_leaves=leaves([n for n in diff if diff[n]>0]),
                   negative_leaves=leaves([n for n in diff if diff[n]<0]))
def main():
    summary=[];faces=[];pairs=[];cells=[]
    for policy in ['local','run','flat','unshared','plain']:
        inp=policy if policy in ('local','run','flat') else 'local'
        data=[d for d in read(OUT/(inp+'.tsv')) if eligible(d) and d['sample']!='example']
        if policy=='unshared':data=[d for d in data if d['shared']=='0']
        if policy=='plain':data=[d for d in data if '^' not in d['pattern']]
        scored=list(score(data))
        if policy=='local':save(OUT/'predictions.tsv',scored)
        summary.extend(evaluate(scored,policy,faces))
        for k,rows in group(data,lambda d:(d['sample'],d['cups'],d['code'])).items():
            n=sum(int(d['linked']) for d in rows)
            cells.append(dict(policy=policy,sample=k[0],cups=k[1],code=k[2],linked=n,separate=len(rows)-n,total=len(rows)))
        if policy in ('local','run','flat'):
            for rule in (['all','unshared','plain','internal','before','after','both'] if policy=='local' else ['all']):
                pairs.extend(match(data,policy,rule))
    for file,rows in [('summary',summary),('faces',faces),('counts',cells),('pairs',pairs),('pair-counts',summarize(pairs))]:
        save(OUT/(file+'.tsv'),rows)
if __name__=='__main__':main()
