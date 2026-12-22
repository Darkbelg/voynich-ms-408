from .base import *
from functools import lru_cache
from math import log2
MODELS=('freq','flank','stop','turn','join','other')
def fit(allrows,band):
    counts=defaultdict(Counter)
    lengths=Counter()
    for t in allrows:
        if t['band'] in ('0',band):continue
        lengths[int(t['n']),int(t['m'])]+=1
        for side,neigh in [('A','left'),('B','right')]:
            w=t[side]
            n=w.count(' ')+1
            for key in ('freq','@'+t[neigh],t['role']):
                counts[side,n,key][w]+=1
    @lru_cache(None)
    def total(c,n,key):return counts[c,n,key].total()
    def prob(c,n,f,key,w):
        def calc(cat,prior):
            return (counts[c,n,cat][w]+20*prior)/(total(c,n,cat)+20)
        p=counts[c,n,'freq'][w]/max(1,total(c,n,'freq'))
        if key=='freq':return p
        q=calc('@'+f,p)
        return q if key=='flank' else calc(key,q)
    @lru_cache(1024)
    def guesses(c,n,f,key,first):
        dist={w:prob(c,n,f,key,w) for w in counts[c,n,'freq'] if not first or w.split()[0]==first}
        peak=max(dist.values(),default=0)
        return sorted(w for w,x in dist.items() if abs(peak-x)<1e-14),sum(dist.values())
    def evaluate(t):
        ab=(t['A']+' '+t['B']).split()
        gaps=list(map(int,t['gaps'].split()))
        n,m=int(t['n']),int(t['m'])
        rec=dict(t)
        cuts=range(max(1,n+m-7),min(7,n+m-1)+1)
        for key in MODELS+('size','gap'):
            def value(j):
                z=lengths[j,n+m-j]
                if key=='size':return z
                if key=='gap':return gaps[j-1]
                return z*prob('A',j,t['left'],key,text(ab[:j]))*prob('B',n+m-j,t['right'],key,text(ab[j:]))
            vals={j:value(j) for j in cuts}
            hi=max(vals.values())
            wins=[j for j,x in vals.items() if x==hi or (hi>0 and abs(hi-x)<1e-12*hi)] if hi or key=='gap' else []
            rec[key+'_at']=' '.join(map(str,wins))
            rec[key+'_cut']=int(n in wins)/max(1,len(wins))
            rec[key+'_supported']=int(vals[n]>0)
            if key not in MODELS:continue
            for head in (False,True):
                name=('h_' if head else '')+key
                scores=[]
                for c,k,f in [('A',n,t['left']),('B',m,t['right'])]:
                    w=t[c]
                    top,scale=guesses(c,k,f,key,w.split()[0] if head else '')
                    p=prob(c,k,f,key,w)/scale if scale else 0
                    a=int(w in top)/max(1,len(top))
                    scores.append((a,p))
                    rec[name+c]=a
                    rec[name+c+'log']=log2(p) if p else ''
                    rec[name+c+'guess']='|'.join(top)
                (a,p),(b,q)=scores
                rec[name+'AB']=a*b
                rec[name+'ABlog']=log2(p*q) if p*q else ''
        return rec
    return evaluate
def main():
    out=[]
    for mode in ('book','px'):
        data=list(table(OUT/(mode+'.tsv')))
        for band in map(str,range(7)):
            test=fit(data,band)
            out.extend(test(t) for t in data if t['band']==band and t['role']!='other' and t['left'])
    write(OUT/'questions.tsv',out)
    print(len(out))
if __name__=='__main__':main()
