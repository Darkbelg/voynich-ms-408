from join import *
def reps(sides):
    refs=defaultdict(list)
    for s in sides:
        for r,state,g in rows(s,'index'):
            for i,a in enumerate(g):
                if i and clean(a) and g[i-1][-1].seg==a[0].seg:refs[key(a)].append(a[0].ink)
    return refs
def alternatives(tail):
    for fix in ('','G75','G87','G1 G87','G2','G5','G64','G57','G63','G3'):yield fix or 'bare',tuple(fix.split())+tail
if __name__=='__main__':
    scans=[s for s in p if band(s)=='early']
    refs=reps(scans)
    for typ in ('wrap','fragment','inside'):
        c0=Counter();c1=Counter();c2=Counter()
        for t,a,b in pairs(scans,'index'):
            if t!=typ or not clean(b) or len(b)<3 or b[0].base!=y:continue
            u=key(b[1:]);c1[u[:1]]+=1
            by={w:len(refs[v])-(b[0].ink in refs[v]) for w,v in alternatives(u)}
            c0['n']+=1
            for w,x in by.items():
                if x:
                    c0[w]+=1
                    if x==max(by.values()):c2[u[0],w]+=1
        print(typ,c0,c1,c2.most_common(10))
