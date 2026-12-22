"""Where do longer recurrent labels break outside the ingredient pages?"""
from corpus import *
R=D/'results'
def audit():
    z=read(R/'placements.tsv')
    src={x['first']:tuple(x['actual'].split()) for x in z if x['assigned'] not in ['vessel','edge'] and '?' not in x['actual'] and x['tentative']=='0' and len(x['actual'].split())>=4}
    nms=defaultdict(list)
    for k,t in src.items():nms[t].append(k)
    lengths={len(x) for x in nms}
    sums=Counter();trials=Counter();nexts=defaultdict(Counter);prevs=defaultdict(Counter);splits=defaultdict(Counter)
    examples=[]
    for r in load(True):
        if r.d=='ingredient':continue
        ranges=list(r.groups)
        breaks={j for j,k in ranges}
        for i,(j,k) in enumerate(ranges):
            if not ok(r,j,k):continue
            u=r.strict[j:k];sums[u]+=1
            if (j,k) in r.trial:trials[u]+=1
            if i+1<len(ranges):
                h=ranges[i+1][1]
                if not ok(r,k,h):continue
                v=r.strict[k:h]
                nexts[u][v]+=1;prevs[v][u]+=1
        for n in lengths:
            for j in range(len(r.m)-n+1):
                k=j+n;t=r.strict[j:k]
                if t not in nms or not ok(r,j,k):continue
                inner=tuple(i-j for i in range(j+1,k) if i in breaks)
                if j not in breaks or (k!=len(r.m) and k not in breaks):continue
                splits[t][inner]+=1
                if n>=7:examples.append(dict(labels=' '.join(nms[t]),breaks=','.join(map(str,inner)),**r.at(j,k)))
    tab=[]
    for t,paths in splits.items():
        for breaks,count in paths.items():
            if len(breaks)!=1:continue
            a,b=t[:breaks[0]],t[breaks[0]:]
            tab.append(dict(labels=' '.join(nms[t]),length=len(t),cut=breaks[0],cases=count,unsplit=sums[t],other_paths=sum(paths.values())-count-sums[t],left_runs=sums[a],right_runs=sums[b],left_trial=trials[a],right_trial=trials[b],next_types=len(nexts[a]),prev_types=len(prevs[b]),reverse=nexts[b][a]))
    table(R/'boundaries.tsv',sorted(tab,key=lambda x:(-x['length'],-x['cases'],x['labels'])))
    table(R/'long-examples.tsv',examples)
if __name__=='__main__':audit()
