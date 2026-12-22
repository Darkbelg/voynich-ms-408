"""Fit equal-weight role and contextual probabilities as sensitivity only."""
from secondary import *
def train(trainrows):
    c=defaultdict(Counter)
    for t in trainrows:
        for i,k in enumerate(['A','B']):
            side=t['left' if i==0 else 'right']
            w=t[k]
            for label in ('*',side,t['role']):
                c[k,len(w.split()),label][w]+=1
    @lru_cache(None)
    def predict(k,length,side,role):
        f=c[k,length,'*']; x=c[k,length,side]; r=c[k,length,role]
        n=f.total();nd=n*(x.total()+20);nr=r.total()
        numbers={}
        for w in f:
            a=x[w]*n+20*f[w]
            numbers[w]=a*nr+r[w]*nd if nr else a
        total=sum(numbers.values())
        assert total==(2*nr*nd if nr else nd)
        maximum=max(numbers.values())
        ties=sum(u==maximum for u in numbers.values())
        return maximum,ties,total,numbers
    def score(t):
        result={}
        for role in TASKS[2:]+['flank']:
            for k,side in zip(('A','B'),('left','right')):
                hi,ties,n,d=predict(k,len(t[k].split()),t[side],role)
                mass=d.get(t[k],0)
                result[role+k]=int(mass==hi)/ties
                result[role+k+'log']=log2(mass/n) if mass else ''
            result[role+'AB']=result[role+'A']*result[role+'B']
        return result
    return score
def main():
    obs=[r for r in prepare() if r['supply']=='0']
    orig=list(table(OUT/'extracted.tsv'))
    for mode in ('book','px'):
        for band in range(7):
            model=train([r for r in orig if r['mode']==mode and int(r['band']) not in (0,band)])
            for t in obs:
                if int(t['band'])!=band or t['mode']!=mode:continue
                result=model(t)
                assert t['flankAB']==result['flankAB']
                t['scores']=result
    data=[]
    for mode in ('book','px'):
        for held in ('development','reserve'):
            for role in ('stop','turn','join'):
                for strict in (0,1):
                    pool=[r for r in obs if r['role']==role and r['mode']==mode and (r['band']=='0')==(held=='reserve') and r['strict']>=strict]
                    for guess in ('flank','stop','turn','join','other'):
                        vals=[r['scores'] for r in pool]
                        result=dict(mode=mode,split=held,role=role,strict=strict,n=len(vals),guess=guess)
                        for criterion in ('A','B','AB'):
                            result[criterion]=round(sum(v[guess+criterion] for v in vals),4)
                            if criterion!='AB':
                                probs=[v[guess+criterion+'log'] for v in vals if v[guess+criterion+'log']!='']
                                result['covered'+criterion]=len(probs)
                                result['log'+criterion]=round(mean(probs),5) if probs else ''
                        data.append(result)
    write(OUT/'weights.tsv',data)
if __name__=='__main__':main()
