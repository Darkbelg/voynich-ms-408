"""Look for a return to the opening within two consecutive aligned stars."""
import sys
from pathlib import Path
from collections import defaultdict, Counter
from itertools import pairwise
from hashlib import sha256
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import book,rows,table,write,HERE
from evidence.twosides19.base import full,box,gap
def load():
    assert sha256((HERE/'twosides19/alignment.tsv').read_bytes()).hexdigest()=='1f261c2f3257060eab129bdb1fa65cae0252fa3504e9018d74968a0e36ad1b41'
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b':
        p=book()
    else:
        from evidence.carry.previous import pages
        p=pages('edition20')
    rr=rows(p)
    stars=defaultdict(list)
    for t in table(HERE/'twosides19/alignment.tsv'):
        s=int(t['scan'])
        stars[s].append(int(t['target']) if int(t['retained']) else None)
    a={}
    for s,ks in stars.items():
        pg=p[s-1]
        for r in rr[s]:
            if r.kind=='line' and not r.bad and not r.unsure and r.n not in pg.get('detachedRows',[]):
                a[s,r.n]=r.sites
    entries=[(s,i,j) for s,ks in stars.items() for i,j in pairwise(ks) if i and j and j>i+1 and all((s,r) in a for r in range(i,j+1))]
    return p,a,entries

def key(u):
    return tuple(map(full,u)) if all(x.codes and x.seg==u[0].seg for x in u) else ()

def edge(pos,last):
    return ('L',pos) if pos<=last-pos else ('R',last-pos)

def windows(u,k):
    for l in range(len(u)-k+1):
        v=key(u[l:l+k])
        if v:
            yield l,edge(l,len(u)-k),v

def groups(u,pg,mode):
    cuts=[0]+[l for l,(x,y) in enumerate(pairwise(u),1)
              if x.seg!=y.seg or (pg['evidence'][x.idx][0]=='space' if mode=='book' else gap(x,y)>=15)]+[len(u)]
    for l,(i,j) in enumerate(pairwise(cuts)):
        v=key(u[i:j])
        if v and 3<=len(v)<=9:
            yield l,(edge(l,len(cuts)-2),len(v)),v

def aligned(u,v):
    a={k:z for i,k,z in u}
    b={k:z for i,k,z in v}
    return [(x,b[k]) for k,x in a.items() if k in b]

def score(p,a,s,i,j,d,control):
    x=a[s,i]
    y=a[s,i+d]
    if control=='mirror':
        b,c=x,a[s,i-d]
    else:
        b,c=a[s,j],y
    meta=dict(control=control,scan=s,first=i,until=j,offset=d,final=int(i+d==j-1))
    def compare(test,starts,targets):
        if not (starts and targets):
            return
        for (u,v) in starts:
            assert len(u)==len(v)
        def hits(idx):
            ds=[sum(q!=r for q,r in zip(u[idx],v[idx])) for u in starts for v in targets if len(u[idx])==len(v[idx])]
            return min(ds,default=-1)
        w,z=hits(0),hits(1)
        if w>=0:
            yield dict(**meta,test=test,seeds=len(starts),targets=len(targets),own=w,other=z)

    for k in (6,8):
        for label,t in [('all',12),('end',12),('middle',24)]:
            starts=aligned(*[[(h,h,z) for h,e,z in windows(v,k) if t-12<=h<t] for v in (x,b)])
            targets=aligned(*[[(h,e,z) for h,e,z in windows(v,k) if label!='end' or e[0]=='R' and e[1]<12] for v in (y,c)])
            yield from compare(label+str(k),starts,targets)
    for mode in ('book','px15-'):
        pg=p[s-1]
        targets=aligned(groups(y,pg,mode),groups(c,pg,mode))
        for l in range(3):
            starts=aligned(*[[(h,(h,len(z)),z) for h,e,z in groups(v,pg,mode) if h==l] for v in (x,b)])
            yield from compare(mode+str(l+1),starts,targets)
            if l==1 and starts and len(starts[0][0])>=4:
                yield from compare(mode+'2short',[(u[1:],v[1:]) for u,v in starts],targets)

def lead(a,s,i,j,r):
    x,y=a[s,i],a[s,r]
    def describe(label,v,k,m):
        u=v[k:k+m]
        return {label+'Start':u[0].ink,label+'End':u[-1].ink,label+'Box':box(u),
                label+'Gaps':' '.join(str(gap(p,q)) for p,q in pairwise(u))}
    for l,u in enumerate(x[:12]):
        for h,v in enumerate(y):
            if l and h and x[l-1].seg==u.seg and y[h-1].seg==v.seg and key([x[l-1]]) and key([x[l-1]])==key([y[h-1]]):continue
            m=0
            for b,c in zip(x[l:],y[h:]):
                if not(b.codes and c.codes and full(b)==full(c) and b.seg==u.seg and c.seg==v.seg):break
                m+=1
            if m>=6:
                yield dict(scan=s,first=i,until=j,row=r,offset=r-i,length=m,**describe('opening',x,l,m),**describe('target',y,h,m))

def main():
    p,a,E=load()
    D={(s,j):i for s,i,j in E}
    assert len(D)==len(E)==112
    tests=[]
    leads=[]
    for s,i,j in E:
        for d in range(1,j-i):
            leads.extend(lead(a,s,i,j,i+d))
            if i-d>D.get((s,i),i):
                tests.extend(score(p,a,s,i,j,d,'mirror'))
                leads.extend(lead(a,s,i,j,i-d))
            if 2*d==j-i:
                tests.extend(score(p,a,s,i,j,d,'midpoint'))
    write(OUT/'leads.tsv',sorted(leads,key=lambda t:-t['length']))
    write(OUT/'rows.tsv',tests)
    out=[]
    for control in ['mirror','midpoint']:
        for test in sorted({z['test'] for z in tests}):
            for subset in ['all','final','interior','sameHeight','without194']:
                def keep(z):
                    s,i,j=z['scan'],z['first'],z['until']
                    return dict(all=True,final=z['final'],interior=not z['final'],sameHeight=(i-D.get((s,i),i)==j-i),without194=s!=194)[subset]
                group=[z for z in tests if z['control']==control and z['test']==test and keep(z)]
                if not group:continue
                for m in [0,1]:
                    wins=Counter((z['own']<=m,z['other']<=m) for z in group)
                    out.append(dict(control=control,test=test,subset=subset,maxChanges=m,
                         rows=len(group),openings=len({(z['scan'],z['first']) for z in group}),scans=len({z['scan'] for z in group}),
                         ownOnly=wins[True,False],otherOnly=wins[False,True],both=wins[True,True],neither=wins[False,False]))
    write(OUT/'scores.tsv',out)

if __name__=='__main__':main()
