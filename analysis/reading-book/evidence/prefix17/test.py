from .find import *
from itertools import combinations
from functools import lru_cache
from statistics import median,mean
from bisect import bisect_left
def parts(z,key):
    d=defaultdict(list)
    for t in z:d[tuple(t[k] for k in key.split())].append(t)
    return d.items()
def prepare():
    g=list(table(D/'groups.tsv'))
    for t in g:
        for key in ('scan','row','third','sites','px','head','band'):t[key]=int(t[key])
        t['initial']=t['rest'].split()[0]
    return g
def repeat(g):
    frames=[]
    counts=[]
    for (cut,),v in parts(g,'k'):
        for require in ('',' left',' left right',' left right third'):
            for heads in ('012','12','02','01'):
                n,sites,scans,types,single,largest=0,set(),set(),set(),0,0
                for _,records in parts(v,'scan rest'+require):
                    bins=[[t for t in records if t['head']==int(h)] for h in heads]
                    if any(not q for q in bins):continue
                    combos=product(*bins)
                    choices=[q for q in combos if len(set(t['row'] for t in q))==len(q)]
                    if not choices:continue
                    n+=1
                    if cut=='15' and require==' left right' and heads=='012':
                        frames.extend({**t,'frame':n} for t in records)
                    for q in choices:
                        for t in q:
                            sites.add(t['first'])
                            scans.add(t['scan'])
                            types.add(t['rest'])
                            largest=max(largest,t['sites'])
                            if not t['band']:single+=1
                counts.append(dict(cut=cut,within='scan'+require,heads=heads,frames=n,types=len(types),scans=len(scans),sites=len(sites),longest=largest))
    write(D/'frames.tsv',frames)
    write(D/'matches.tsv',counts)
def credit(vals,truth):
    best=max(vals.values(),default=0)
    if not best or vals[truth]<best:return 0
    return 1/sum(v==best for v in vals.values())
def predict(g):
    trials=[]
    for (cut,),v in parts(g,'k'):
        for (f,),gg in parts(v,'band'):
            train=[t for t in v if t['band'] and t['band']!=f]
            assert not ({leaf(t['scan']) for t in train}&{leaf(t['scan']) for t in gg})
            raw=defaultdict(set)
            c=defaultdict(Counter)
            for x in train:
                y=x['rest']
                for init in ('',x['initial']):
                    raw[x['sites'],init].add((x['px'],y))
                for fkey in ((),(x['left'],x['right'])):
                    c[fkey,x['head']][y]+=1
            raw={k:sorted(v) for k,v in raw.items()}
            @lru_cache(maxsize=10000)
            def classify(n,init,width,flanks):
                vv=raw.get((n,init),[])
                pool={y for _,y in vv[bisect_left(vv,(width-15,)):bisect_left(vv,(width+16,))]}
                h=[c[flanks,i] for i in range(3)]
                def votes(seq):
                    a={y:sum(h[i][y] for i in seq) for y in pool}
                    if flanks:
                        p={y:sum(c[(),i][y] for i in seq) for y in pool}
                        total=sum(p.values()) or 1
                        a={y:a[y]+5*p[y]/total for y in pool}
                    best=max(a.values(),default=0)
                    return {y for y in pool if best and a[y]==best}
                return pool,[votes(seq) for seq in ((0,),(1,),(2,),(0,1,2),(1,2),(0,1),(0,2))]
            for t in gg:
                if t['head']==0:continue
                y=t['rest']
                for known in (1,0):
                    for flank in (0,1):
                        z=(t['left'],t['right']) if flank else ()
                        initial=t['initial'] if known else ''
                        pool,guesses=classify(t['sites'],initial,t['px'],z)
                        hits={key:1/len(a) if y in a else 0 for key,a in zip(('bare','ring','double','all','marked','nodouble','noring'),guesses)}
                        trials.append(dict(cut=cut,scan=t['scan'],row=t['row'],first=t['first'],band=f,head=t['head'],known=known,flank=flank,initial=t['initial'],n=t['sites'],pool=len(pool),available=int(y in pool),seen=int(c[(),t['head']][y]>0),**hits))
    write(D/'trials.tsv',trials)
    scores=[]
    for t in trials:t['split']='reserve' if not t['band'] else 'dev'
    for k,z in parts(trials,'cut split head known flank'):
        cut,panel,head,known,flank=k
        for scope,v in [('all',z),('contested',[t for t in z if t['pool']>1]),('unseen',[t for t in z if not t['seen']]),('G3',[t for t in z if t['initial']=='G3']),('other',[t for t in z if not t['initial'].startswith('G3')])]:
            if not v:continue
            def add(name):
                return round(sum(t[name] for t in v),3)
            diffs=[sum(t['ring']-t['bare'] for t in q) for _,q in parts(v,'scan')]
            scores.append(dict(cut=cut,split=panel,head=head,known=known,flank=flank,scope=scope,trials=len(v),available=add('available'),**{key:add(key) for key in hits},ahead=sum(d>1e-8 for d in diffs),behind=sum(d< -1e-8 for d in diffs),scans=len(diffs)))
    write(D/'scores.tsv',scores)
if __name__=='__main__':
    g=prepare()
    repeat(g)
    predict(g)
