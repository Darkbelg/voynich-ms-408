"""Look in both directions. All match counts independent of space labels and test leaf."""
from .base import *
from .select import blocks
from functools import lru_cache

def contexts(ps):
    for s,r,u,x in fragments(ps):
        for side in ['right','left']:
            dr=1 if side=='right' else -1
            X,U,T=x[::dr],u[::dr],TARGET[::dr]
            for i in range(3,len(X)):
                if X[i-3:i]!=T[-3:]:continue
                k=3
                while k<7 and i>k and X[i-k-1]==T[-k-1]:k+=1
                yield s,side,k,U[i-1].ink,U[i].ink,X[i:i+5],X[i:]
def visible(xs,n):
    return len(xs)>=n and '?' not in xs[:n]
def events(xs):
    if visible(xs,3):yield 'free',(),xs[:3]
    for n in range(1,4):
        for w in (1,2):
            if visible(xs,n+w):yield 'gap',xs[n:n+w],xs[:n]
def run(ps):
    # For each reference context, tally all lengths together and per held leaf.
    ref=defaultdict(Counter)
    data=list(contexts(ps))
    def seasons(s):
        return [0]+([1] if band(s) and leaf(s)!=193 else [])
    for s,side,k,anchor,start,x,_ in data:
        for mode,end,ans in events(x):
            for depth in range(3,k+1):
                for split in seasons(s):
                    for who in [leaf(s),0]:
                        ref[split,who,side,depth,mode,end][ans]+=1
    @lru_cache(maxsize=None)
    def lookup(split,f,side,k,mode,end,n):
        c=ref[split,0,side,k,mode,end]-ref[split,f,side,k,mode,end]
        if n:c=Counter({a:b for a,b in c.items() if len(a)==n})
        return c.total(),sorted(c.items(),key=lambda z:(-z[1],z[0]))[:3]
    out=[];held=[]
    for s,side,k,anchor,start,x,tail in data:
        if leaf(s)==193:continue
        def display(seq):
            return ' '.join(seq if side=='right' else seq[::-1])
        def trial(n,end,mode,missing):
            record=dict(scan=s,leaf=leaf(s),reserve=int(band(s)==0),side=side,k=k,anchor=anchor,start=start,
                        test=mode,n=n,actual=display(tail[:n]),far=display(end),full=int(visible(x,5)))
            for split in (0,1):
                def results(d,known=0):
                    return lookup(split,leaf(s),side,d,mode,end,known)
                mid=next((d for d in range(k,3,-1) if results(d)[0]>=5),3)
                for name,depth,length in [('three',3,0),('exact',k,0),('back',mid,0),('fixed',3,n)]:
                    support,top=results(depth,length)
                    seq,count=top[0] if top else ((),0)
                    prefix=('strict' if split else '')+name
                    record.update({prefix:display(seq),prefix+'N':support,prefix+'Votes':count,prefix+'D':depth})
                    if missing:record[prefix+'Others']=' / '.join(display(u)+' ('+str(v)+')' for u,v in top[1:])
            (held if missing else out).append(record)
        for mode,end,ans in events(x):
            if mode=='free' or len(end)==2:trial(len(ans),end,mode,False)
        if k>=4 and x[0]=='?':
            n=next((j for j,t in enumerate(tail) if t!='?'),len(tail))
            z=tail[n:]
            trial(n,z[:2] if visible(z,2) else z[:1],'gap',True)
            trial(3,(),'free',True)
    return out,held
def main():
    out,held=run(edition())
    write(OUT/'test.tsv',out)
    write(OUT/'predicted.tsv',held)
    assert len(held)==36
    groups=defaultdict(list)
    for t in out:
        for k in (t['k'],'all'):
            for sample in ['all']+(['reserve'] if t['reserve'] else [])+(['balanced'] if t['full'] else []):
                for n in (0,t['n']):
                    groups[t['side'],t['test'],k,sample,n].append(t)
    report=[]
    for (side,mode,k,sample,n),v in groups.items():
        rec=dict(side=side,mode=mode,k=k,sample=sample,n=n,total=len(v),leaves=len({t['leaf'] for t in v}))
        for label in ('three','exact','back','fixed'):
            for prefix in ('','strict'):
                key=prefix+label
                rec[key]=sum(t['actual']==t[key] for t in v)
                rec[key+'Missing']=sum(not t[key] for t in v)
        report.append(rec)
    write(OUT/'scores.tsv',report)
if __name__=='__main__':main()
