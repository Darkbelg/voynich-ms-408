"""Hold the surroundings and prefix fixed, changing the three proposed alternatives."""
from choices import *
def swap(pp):
    examples=[];totals=[];contexts=[]
    for mode in ('index','trial'):
        frames=defaultdict(list)
        for s,w,q in groups(pp,mode):
            if s in (148,154):continue
            for i,k in enumerate(q[1:-1],1):
                if not q[i-1] or not q[i+1] or w[i-1][0].line!=w[i+1][0].line:continue
                if k[-2:-1]!=('G64',):continue
                term=k[-1]
                if term not in ('G75','G13.1','G13.2'):continue
                key=(q[i-1],k[:-2],q[i+1])
                rec=dict(mode=mode,term=term,prefix=string(k[:-2]),**locations(w[i-1:i+2]))
                frames[key].append(rec);contexts.append(rec)
        for (u,p,v),pairs in frames.items():
            for a,b in combinations(pairs,2):
                if a['term']==b['term'] or a['scan']==b['scan']:continue
                examples.append(dict(mode=mode,prefix=string(p),before=string(u),after=string(v),
                    pair=string(sorted([a['term'],b['term']])),first=a['term'],first_ink=a['ink'],second=b['term'],second_ink=b['ink']))
        for prefix in [False,True]:
            for a,b in combinations(('G13.1','G13.2','G75'),2):
                total=Counter()
                for (u,p,v),hits in frames.items():
                    if bool(p)!=prefix:continue
                    aa=[r['scan'] for r in hits if r['term']==a]
                    bb=[r['scan'] for r in hits if r['term']==b]
                    total['left']+=len(aa);total['right']+=len(bb)
                    total['overlap']+=int(any(i!=j for i in aa for j in bb))
                totals.append(dict(mode=mode,prefix=int(prefix),first=a,second=b,**total))
    store('swap',examples,['mode','prefix','before','after','pair','first','first_ink','second','second_ink'])
    store('swap-counts',totals);store('swap-contexts',contexts)
if __name__=='__main__':swap(pages())
