"""Cross-family predictions with features fixed in model-plan.md. Python standard library."""
from study import *
def sigmoid(z):return 1/(1+math.exp(-max(-40,min(40,z))))
def fit(train,mode):
    indices=defaultdict(list)
    for i,(r,y,f) in enumerate(train):
        for k,x in f.items():
            if k[0] in mode and x:indices[k].append((i,x))
    zs=[0.]*len(train)
    ys=[t[1] for t in train]
    w=Counter()
    for sweep in range(1500):
        change=0
        for k,ix in indices.items():
            lam=0 if k=='B0' else 2
            g=-w[k]*lam
            h=lam
            for i,x in ix:
                p=sigmoid(zs[i])
                g+=(ys[i]-p)*x
                h+=p*(1-p)*x*x
            delta=max(-1,min(1,g/h))
            change=max(change,abs(delta))
            for i,x in ix:zs[i]+=delta*x
            w[k]+=delta
        if change<0.00005:break
    print('fit',mode,len(indices),'sweeps',sweep+1,'change',round(change,6),flush=True)
    return w
def features():
    raw=project(split())
    width={int(r['order']):int(r['width']) for r in rows(A.parent/'index.csv',',')}
    ends={(n,int(line)):max((int(m[9]) for j in runs for m in raw[n,j]),default=None)
              for n in split() for line,runs in mapdata[str(n)]['rows'].items()}
    keep={r['family'] for r in get('families.tsv') if min(int(r['development'+s]) for s in forms)>0}
    for part in parts:
        for fam,lab,i,j,r in positions(d[part]):
            if fam not in keep or not r['row'] or float(r['rotation']): continue
            n,y=int(r['scan']),int(r['row'])
            m=raw[n,int(r['word'])][j]
            assert m[5]==lab
            x=(int(m[7])+int(m[9]))/2
            prev=ends.get((n,y-1))
            if y>1 and prev is None:continue
            zone='top' if y==1 else 'clear' if x>=prev+60 else 'under' if x<=prev-60 else 'edge'
            px=x/width[n]
            stats=dict(part=part,block=r['block'],scan=n,row=y,word=r['word'],ink=m[2],family=fam,truth=lab,
                       firm=int(firm(r)),zone=zone,above=prev,x=x,left=near(part,i,-1),right=near(part,i,1))
            f={'B0':1,'Bf'+fam:1,'Bl'+('^'+fam)[j]:1,'Br'+(fam+'$')[j+1]:1,'Bstart':int(j==0),'Brgn'+r['region']:1,
               'Lp'+r['before']:1,'Lq'+r['after']:1,'Lx':px-.5,'Lfirst':int(r['initial']),'Lzone'+zone:1}
            for field,sign in [('left',-1),('right',1)]:
                t=known(stats[field])
                if t:
                    prefix='N'+field
                    f[prefix+'cue'+cue(t,sign)]=1
                    f[prefix+'near'+t[::sign][0]]=1
                    if '?' not in t:f[prefix+'run'+t]=1
            yield stats,int(lab=='△'),f
def summarise(rr):
    print('n',len(rr),Counter(r['truth'] for r in rr),'by zone',Counter((r['zone'],r['truth']) for r in rr))
    for mode in ['B','BL','BN','BLN']:
        error=[(r[mode]-int(r['truth']=='△'))**2 for r in rr]
        print(mode,round(mean(error),4),[sum((r[mode]>=.5)==(lab=='△') and r['truth']==lab for r in rr) for lab in forms])
    vote=Counter()
    for b in sorted(set(r['block'] for r in rr)):
        def loss(m):return mean((r[m]-int(r['truth']=='△'))**2 for r in rr if r['block']==b)
        vote['neighbours' if loss('BLN')<loss('BL') else 'layout']+=1
    print('block comparisons',vote)
def main():
    allrows=list(features())
    train=[x for x in allrows if x[0]['part']=='development' and x[0]['family']!=focus]
    print('train',len(train),len(set(x[0]['family'] for x in train)),flush=True)
    for mode in ['B','BL','BN','BLN']:
        w=fit(train,mode)
        for r,y,f in allrows:r[mode]=sigmoid(sum(w[k]*x for k,x in f.items()))
    records=[r for r,y,f in allrows]
    save('probabilities.tsv',records)
    for focal in [False,True]:
        print('target',focal)
        test=[r for r in records if r['part']=='test' and (r['family']==focus)==focal]
        summarise(test)
        print('firm')
        summarise([r for r in test if r['firm']])
        print('without adjacent target')
        summarise([r for r in test if not any(target.search(r[k]) for k in ('left','right'))])
        tally=Counter()
        for fam in {r['family'] for r in test}:
            rates=[]
            for zones in [('clear','top'),('under',)]:
                z=[r['truth']=='△' for r in test if r['family']==fam and r['zone'] in zones]
                if z:rates.append(mean(z))
            if len(rates)==2:tally['higher' if rates[0]>rates[1] else 'tie' if rates[0]==rates[1] else 'lower']+=1
        print('per family direction △ rate open/top versus under',sorted(tally.items()))
if __name__=='__main__':main()
