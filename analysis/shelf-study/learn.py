from corpus import *
rr=load()
def windows(n,rr=rr):
    for r in rr:
        for j in range(len(r.m)-n+1):
            if ok(r,j,j+n):yield r,j,r.strict[j:j+n]
def report():
    for d in ('stars','herbal','water','ingredient','wheels'):
        for name,f in [('star',lambda r:r.star),('first',lambda r:r.n==1),('other',lambda r:r.n>1 and not r.star)]:
            q=[r for r in rr if r.d==d and r.k=='line' and f(r)]
            if not q:continue
            print(d,name,len(q),[(t,sum(r.strict[0]==t for r in q),sum(r.strict[1:].count(t) for r in q)) for t in ['G7a','G7b','G3','G3a','G3b']])
    for n in range(3,8):
        c=defaultdict(Counter)
        pp=defaultdict(set)
        for r,j,t in windows(n):
            reg=r.d if r.k=='line' else r.d+'-'+r.k
            c[t][reg]+=1
            pp[t].add(r.s)
        for reg in ('water','ingredient'):
            def score(t):
                x=c[t]
                return (x[reg]*x[reg+'-label']*x['stars']/(x.total()+10))*(1-(x.total()-x[reg]-x['stars']-x[reg+'-label'])/x.total())**3
            best=sorted((t for t,v in c.items() if v[reg]>=3 and v[reg+'-label']>=1 and v['stars']>=2),key=score,reverse=True)
            print(n,reg,[(slug(t),c[t][reg],c[t][reg+'-label'],c[t]['stars'],c[t].total()) for t in best[:3]])
        for s in (4,7,74):
            x=Counter(t for r,j,t in windows(n,[r for r in rr if r.s==s]) if len(pp[t])>1)
            top=sorted((t for t in x if x[t]>1 and c[t]['stars']),key=lambda t:(len(pp[t]),-x[t]))
            if top:print(s,[(slug(t),x[t],len(pp[t]),c[t]['stars']) for t in top[:2]])
if __name__=='__main__':report()
