"""Follow-up to test.py. Uses only current book groups and interval locations."""
from test import d,table,save,Counter,defaultdict,example,C,B,read
from itertools import product

def rows(n):return list(table(d/(n+'.tsv')))
loc={int(r['word']):r for r in rows('locations')}
seq={w:tuple(z['forms'].split()) for w,z in loc.items()}
def sides(w):
    # Require direct neighbours in this row. Missing or excluded groups block matches.
    if loc[w]['left']=='1' or loc[w]['right']=='1':return
    if not all(i in loc and loc[i]['line']==loc[w]['line'] and loc[i]['scan']==loc[w]['scan'] for i in [w-1,w+1]):return
    return (seq[w-1],seq[w+1])
def features(l,r):
    return {'left':l, 'right':r,'last_two':l[-2:],'first_two':r[:2]}
ins=defaultdict(list)
for w,q in seq.items():
    if len(q)<3 or q[-1]!=C or not sides(w):continue
    ins[q[:-1]].append((w,0))
    if len(q)>=4 and q[-2]==B:ins[q[:-2]].append((w,1))
needle={base:obs for base,obs in ins.items() if {k for w,k in obs if loc[w]['sample']=='fit'}=={0,1}}
training=defaultdict(lambda:defaultdict(Counter))
for base,obs in needle.items():
    for w,k in obs:
        if loc[w]['sample']=='fit':
            for key,feat in features(*sides(w)).items():training[key][feat][k]+=1
def value(w,key):
    c=training[key][features(*sides(w))[key]]
    return (c[1]+1)/(2+c.total())
trials=[];pairs=defaultdict(list)
for base,obs in ins.items():
    for w,k in obs:
        r=loc[w]; g=r['sample'],r['scan'],r['entry'],read(base)
        pairs[g].append((w,k))
for g,obs in pairs.items():
    if {k for w,k in obs}!={0,1}:continue
    i,j=(next(w for w,k in obs if k==v) for v in [1,0])
    for key in training:
        a,b=value(i,key),value(j,key)
        trials.append([*g,i,j,key,a,b,1 if a>b else 0 if a<b else 0.5])
save('context','sample scan entry base long short side long_score short_score credit',trials)
for k in training:
    print(k, Counter(r[-1] for r in trials if r[-4]==k and r[0]=='check'))
matches=[]
for base,obs in ins.items():
    for i,j in product((w for w,k in obs if k),(w for w,k in obs if not k)):
        if loc[i]['scan']==loc[j]['scan']:continue
        l,r=sides(i); p,q=sides(j)
        def nfront(x,y):return next((i for i,(a,b) in enumerate(zip(x,y)) if a!=b),min(len(x),len(y)))
        a,b=nfront(l[::-1],p[::-1]),nfront(r,q)
        if l!=p and r!=q and min(a,b)<2:continue
        matches.append((int(l==p)+int(r==q),len(base)+a+b,a,b,int(l==p),int(r==q),i,j,read(base),loc[i]['sample'],loc[j]['sample'],int(all(loc[w]['firm']=='1' for w in (i,j)))))
matches.sort(key=lambda t:(-t[0],-t[1],t[6:8]))
save('frames','sides shared_without_curl on_left on_right whole_left whole_right long short base long_sample short_sample firm',matches)
print('frames',Counter(t[0] for t in matches))
sums=[]
for mode in ('exact','inner','no_start'):
    for sample in ['fit','check','pilot','all']:
        take=lambda z:z['mode']==mode and (sample=='all' or z['sample']==sample)
        edges=[z for z in rows('edge') if take(z)]
        for sub in ['all','five']:
            e=[z for z in edges if sub=='all' or z['opening']==read(example)]
            inside=right=pred=total=0
            for z in e:
                li,lr,si,sr=[int(z[k]) for k in ('long_inside','long_end','short_inside','short_end')]
                total+=li+lr+si+sr; inside+=si; right+=sr
                pred+=(lr+sr)*(si+sr)/(li+lr+si+sr)
            sums.append([mode,sample,'edge_'+sub,len(e),total,inside+right,right,round(pred,2)])
        if mode=='no_start':continue
        # Compare mixed pairs straddling a star to within-entry mixed pairs at the same row distances.
        other=[z for z in rows('distances') if take(z)]
        mixed=defaultdict(Counter)
        for z in other:
            if z['long_first']==z['long_second']: continue
            mixed[z['scan'],z['opening'],z['lines']][z['same_entry'],z['long_first']]+=1
        g=[c for c in mixed.values() if all(c[v,'0']+c[v,'1']>0 for v in '01')]
        matched=sum(c['1','1']+c['1','0'] for c in g)
        ctrl=sum((c['1','0']+c['1','1'])*c['0','1']/(c['0','1']+c['0','0']) for c in g)
        sums.append([mode,sample,'same_distance',len(g),len(other),matched,sum(c['1','1'] for c in g),round(ctrl,2)])
save('comparison','mode sample metric strata pool eligible observed expected',sums)
print([r for r in sums if r[0]=='exact' and r[1] in ['check','all']])
# Remove the effect of entry length by keeping the number and position of short forms
# and counting each longer spelling expected under redistribution on the same scan.
for sample in ('fit','check','pilot','all'):
    groups=defaultdict(list)
    for w,z in loc.items():
        if sample=='all' or z['sample']==sample:groups[z['scan']].append(w)
    measures=Counter()
    for scan,ws in groups.items():
        byentry=defaultdict(Counter)
        for w in ws:byentry[loc[w]['entry']][seq[w]]+=1
        pop=Counter(seq[w] for w in ws)
        for ext in byentry.values():
            for q,n in ext.items():
                if len(q)<3 or q[-1]!=C:continue
                l=q[:-1]+(B,C)
                if not pop[l]:continue
                measures['units']+=1
                measures['repeats']+=int(n>1)
                measures['with_long']+=int(ext[l]>0)
                measures['longs']+=ext[l]
                measures['expected']+=(ext.total()-n)*pop[l]/(pop.total()-pop[q])
    print(sample,measures)

# Post hoc controls on the four frame matches. Keep the two surrounding groups
# together. Within each opening and scan, allocate the long/short choices at
# random among comparable interior sites. By linearity this is exact in mean.
from itertools import combinations
scores=[]
for base,obs in ins.items():
    cts=defaultdict(Counter)
    frame=defaultdict(list)
    for w,k in obs:
        cts[loc[w]['scan']][k]+=1
        frame[sides(w)].append((w,k))
    for f,items in frame.items():
        for (i,u),(j,v) in combinations(items,2):
            s,t=loc[i]['scan'],loc[j]['scan']
            if s==t:continue
            if cts[s][1]*cts[s][0]+cts[t][1]*cts[t][0]==0:continue
            p=cts[s][1]/cts[s].total()
            q=cts[t][1]/cts[t].total()
            scores.append([i,j,read(base),int(u!=v),p,q,p*(1-q)+q*(1-p),int(u and v)])
save('both_sides','first second base mixed p_first p_second expected both_long',scores)
print('Both neighbours',len(scores),sum(r[3] for r in scores),sum(r[6] for r in scores),sum(r[7] for r in scores))
