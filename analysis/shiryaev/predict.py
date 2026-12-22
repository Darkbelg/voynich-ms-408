"""Five blocked rotations. Score exact recency options on the same held-out runs."""
from measure import *
GRID=(0,.00025,.0005,.001,.002,.004,.008,.016,.032,.064)
def signals(rows,test,tune):
    uni=Counter();bi=defaultdict(Counter)
    for (n,row,s),ls in rows.items():
        if fold(n) in (test,tune):continue
        prev=()
        for r in ls:
            if r.g:
                uni[r.g]+=1
                if prev:bi[prev][r.g]+=1
            prev=r.g
    # Reserve one count for an open distribution over all possible guide strings.
    # Any guess not in the training vocabulary can still win on local evidence.
    u=sum(uni.values())+1
    top=uni.most_common(1)[0][0]
    scores={test:[],tune:[]}
    page=None
    for (n,row,s),ls in rows.items():
        if fold(n) not in scores:continue
        if n!=page:
            local=Counter();page=n;freq=();count=0
        for i,r in enumerate(ls):
            if not r.g:continue
            if i>=3 and all(t.g for t in ls[i-3:i]):
                p,q,h=[t.g for t in ls[i-3:i]][::-1]
                following=bi[p]
                # Linear combination of global, transition and earlier-on-page counts.
                a=.5/(sum(following.values())+20)
                b=.5/(count+50)
                c=(20*a+50*b)/u
                def probability(x):
                    return a*following[x]+b*local[x]+c*(uni[x]+(1/600)**len(x))
                # Unknown strings unseen in both sources have probability below the mode.
                options={top,*following,*local}
                mode=max(options,key=lambda x:(probability(x),x))
                best=probability(mode)
                prev=(p,q,h)
                scores[fold(n)].append((n,row,r.w,r.g,probability(r.g),freq,mode,best,prev,tuple(map(probability,prev))))
            count+=1
            local[r.g]+=1
            if local[r.g]>local[freq]:freq=r.g
    return scores
def report(rows,policy):
    allrows=[];details=[]
    for test in range(5):
        tune=(test+1)%5
        signals_by_fold=signals(rows,test,tune)
        for k in (1,2,3):
            def gain(d,w):return math.log2(1-w+w*(d[3]==d[8][k-1])/d[4])
            train=signals_by_fold[tune];held=signals_by_fold[test]
            weight=max(GRID,key=lambda w:sum(gain(d,w) for d in train))
            rank=0
            for d in held:
                n,row,w,g,pr,freq,mode,best,prev,px=d
                candidate=prev[k-1]
                pred=candidate if weight+(1-weight)*px[k-1]>(1-weight)*best else mode
                rank+=int(pred==g)
                if k==2 and policy=='book':
                    details.append(dict(scan=n,row=row,run=w,fold=test,target=show(g),two_back=show(candidate),mode=show(mode),
                                        adapted=show(pred),bits=round(gain(d,weight),7)))
            allrows.append(dict(policy=policy,fold=test,source=k,weight=weight,targets=len(held),page_hits=sum(d[3]==d[5] for d in held),
                base_hits=sum(d[3]==d[6] for d in held),mix_hits=rank,copy_hits=sum(d[3]==d[8][k-1] for d in held),
                bits_gain=round(sum(gain(d,weight) for d in held),5)))
    if details:save('predictions',sorted(details,key=lambda d:(d['scan'],d['row'],d['run'])))
    for k in (1,2,3):
        part=[x for x in allrows if x['source']==k]
        total={key:round(sum(x[key] for x in part),5) for key in list(part[0])[4:]}
        allrows.append(dict(policy=policy,fold='all',source=k,weight='varies',**total))
    return allrows
if __name__=='__main__':
    source=data()
    save('prediction',(r for p in ['book','join','clear'] for r in report(segments(source,p),p)))
