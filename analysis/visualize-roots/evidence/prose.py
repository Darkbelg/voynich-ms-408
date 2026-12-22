"""Prediction from paragraphs. Shared rows, order and sensitivity checks."""
from compare import *
def index(ws,firm,minimum):
    d=defaultdict(list)
    for w in ws:
        if ok(w) and (w.strict or not firm) and len(w.seq)>=minimum:d[w.seq].append(w)
    return d
def interval(points,pool,chosen):
    y=points[chosen]
    return (1+sum(points[p]>y for p in pool),sum(points[p]>=y for p in pool))
def shuffle(name,scores,S,metric):
    sets=[[i for i in S if pairs[i]['part']==part] for part in ['root','leaf','head']]
    z=[(g,[target(i) for i in g]) for g in sets if g]
    observed=sum(scores[i][target(i)] for i in S)
    expected=sum(mean(scores[i][p] for p in pool) for g,pool in z for i in g)
    sims=[]
    rng=random.Random(40828)
    for _ in range(9999):
        val=0
        for g,pool in z:
            rng.shuffle(pool)
            val+=sum(scores[i][p] for i,p in zip(g,pool))
        sims.append(val)
    return dict(test=name,metric=metric,drawings=len(S),observed=round(observed,5),expected=round(expected,5),simulations=len(sims),at_least=sum(v+1e-7>=observed for v in sims),fraction=round((1+sum(v+1e-7>=observed for v in sims))/(1+len(sims)),5),lo=round(sorted(sims)[249],5),hi=round(sorted(sims)[9749],5))
def five(i):
    return [faces[r['id']] for r in top[str(i)][pairs[i]['part']]['items']]
def passage_test(name,firm=True,minimum=3,j=0):
    D={p:index(large[p],firm,minimum) for p in pages}
    active=[i for i in pairs if adjacent(i,j)]
    S={i:index(adjacent(i,j),firm,minimum) for i in active}
    count=Counter(x for d in D.values() for x in d)
    F={i:{p:S[i].keys() & D[p].keys() for p in pages} for i in active}
    scores={i:{p:round(sum(math.log(len(pages)/count[x]) for x in sorted(F[i][p])),9) for p in pages} for i in active}
    stats.append(shuffle(name,scores,active,'weighted'))
    stats.append(shuffle(name,{i:{p:len(F[i][p]) for p in pages} for i in active},active,'distinct'))
    for i in active:
        t=target(i)
        matches=F[i][t]
        pool=five(i)
        assert t in pool
        a,b=interval(scores[i],pages,t)
        c,d=interval(scores[i],pool,t)
        for p in pages:
            if name in ['firm','loose']:
                grid.append(dict(test=name,drawing=i,page=p[1],scan=p[0],saved=int(t==p),shortlist=int(p in pool),common=len(F[i][p]),score=scores[i][p]))
        best=max(scores[i].values())
        ranks.append(dict(test=name,drawing=i,target=loc(t),scan=pairs[i]['n'],lines='–'.join(map(str,blocks[i][j])),source=len(S[i]),destination=len(D[t]),common=len(matches),score=scores[i][t],first=a,last=b,five_first=c,five_last=d,top=' '.join(loc(p) for p in pages if scores[i][p]==best) if best else ''))
        for x in sorted(matches,key=lambda x:(count[x],x)):
            shared.append(dict(test=name,drawing=i,target=loc(t),seq=fmt(x),symbol=outline(x),panels=count[x],from_runs=ids(S[i][x]),to_runs=ids(D[t][x])))
    for a,b in itertools.combinations(active,2):
        if pairs[a]['row']!=pairs[b]['row']:continue
        assert adjacent(a,j)==adjacent(b,j)
        def first_hit(a,b):
            return next((w for w in adjacent(a,j) if w.seq in F[a][target(a)]-F[b][target(b)] and w in S[a][w.seq]),None)
        x,y=first_hit(a,b),first_hit(b,a)
        order='missing' if not x or not y else 'forward' if (x.segment,x.x)<(y.segment,y.x) else 'reverse'
        orders.append(dict(test=name,row=pairs[a]['row'],left=a,right=b,first_left=x.r if x else '',first_right=y.r if y else '',order=order))

def caption_test():
    for name,predicate in [('single',main),('extended',full)]:
        active=[i for i in pairs if predicate(i)]
        for kind in ['whole','firm','inside']:
            scores={}
            for i in active:
                w=captions[i][0]
                scores[i]={p:int(w.seq in keys_by_page[p] if kind=='inside' else any(ok(v) and v.seq==w.seq and (kind!='firm' or w.strict and v.strict) for v in large[p])) for p in pages}
            stats.append(shuffle(name,scores,active,kind))
if __name__=='__main__':
    ranks,shared,grid,orders,stats=[],[],[],[],[]
    for args in [('firm',),('loose',False),('four',False,4),('adjacent',True,3,1),('adjacent-loose',False,3,1)]:passage_test(*args)
    caption_test()
    for file,data in [('rank',ranks),('common',shared),('scores',grid),('order',orders),('shuffle',stats)]:save(file+'.tsv',data)
    for r in ranks[:28]:
        l=ranks[ranks.index(r)+28]
        print(r['drawing'],r['target'],r['source'],r['destination'],r['common'],f"{r['first']}–{r['last']}",l['common'],f"{l['first']}–{l['last']}",' '.join(x['symbol']+'-'+str(x['panels']) for x in shared if x['test']=='loose' and x['drawing']==r['drawing'])[:85])
    print('order',Counter((o['test'],o['order']) for o in orders))
    seen=set()
    for i in pairs:
        seen.update(adjacent(i)+adjacent(i,1)+captions[i]+[runs[r] for r in other.get(i,[])]+large[target(i)])
    seen.update(runs[r] for r in [18011501,18011502,17910202,17512101])
    save('passages.tsv',[details(w) for w in sorted(seen,key=lambda w:w.r)])

