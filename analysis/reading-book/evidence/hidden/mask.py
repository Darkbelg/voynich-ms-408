"""Mask the full interior. Only external bodies and optional available room enter the prediction."""
from .predict import *
from dataclasses import dataclass
from itertools import combinations
@dataclass(frozen=True)
class Case:
    scan:int
    row:int
    fold:int
    first:int
    last:int
    left:tuple
    right:tuple
    truth:tuple
    tags:tuple
    space:int
    echo:int
    pos:int
    def keys(self,room):
        prefix=(self.space//40,) if room else ()
        if room:yield prefix
        for n in range(1,4):yield prefix+(self.left[-n:],self.right[:n])
    def copy(self):
        return {k:' '.join(v) if type(v)==tuple else v for k,v in vars(self).items()}

def cases(ps,rs,rule):
    for r in rs:
        for seg,grp in groupby(r.sites,key=lambda a:a.seg):
            u=list(grp)
            edges=[]
            for i in range(1,len(u)):
                a=u[i-1]
                dist=gap(a,u[i])
                if rule=='trial':
                    if ps[r.s-1]['evidence'][a.idx][0]!='space':continue
                elif rule=='old':
                    if a.reason not in ('possible','clear'):continue
                elif not (15 if rule=='15' else 20)<=dist<=150:continue
                edges.append(i+{'left':-1,'right':1}.get(rule,0))
            forms=tuple(map(form,u))
            for j,l in enumerate(edges[:-1]):
                for m in ([1,2] if rule=='mixed' else [1]):
                    if j+m>=len(edges):continue
                    h=edges[j+m]
                    if l<3 or h+3>len(u) or any(not t.codes for t in u[l-3:l]+u[h:h+3]):continue
                    out=forms[l:h]
                    same=(forms[max(0,l-len(out)):l]==out or forms[h:h+len(out)]==out)
                    if m==2:
                        pos=edges[j+1]-l
                        out=out[:pos]+('·',)+out[pos:]
                    yield Case(r.s,r.n,cohort(r),u[l].ink,u[h-1].ink,forms[l-3:l],forms[h:h+3],out,tuple(map(full,u[l:h])),
                              gap(u[l-1],u[h]),int(same),min(2,3*l//len(u)))

class Fit:
    def __init__(self,src,room):
        self.ct=defaultdict(Counter)
        self.room=room
        for t in src:
            self.ct[()][t.truth]+=1
            for key in t.keys(room):self.ct[key][t.truth]+=1
        self.n={k:ct.total() for k,ct in self.ct.items()}
        self.cuts={k:sum(n for v,n in ct.items() if '·' in v) for k,ct in self.ct.items()}
        self.known=self.ct[()]
        self.mode=min(self.known,key=lambda v:(-self.known[v],v))
        self.cache={}
    def probs(self,t,val,limit=9):
        p=self.known[val]/self.n[()]
        for i,k in enumerate(t.keys(self.room)):
            if i>=limit:break
            if k in self.n:p=(self.ct[k][val]+5*p)/(self.n[k]+5)
        return p
    def guess(self,t):
        cut=self.cuts[()]/self.n[()]
        result=[(self.mode,cut)]
        for i,k in enumerate(t.keys(self.room),1):
            if k in self.cache:result.append(self.cache[k])
            elif k in self.n:
                cut=(self.cuts[k]+5*result[-1][1])/(self.n[k]+5)
                pool={result[-1][0],*self.ct[k]}
                best=min(pool,key=lambda v:(-self.probs(t,v,i),v))
                self.cache[k]=(best,cut)
                result.append((best,cut))
            else:result.append(result[-1])
        return result

def score(rows,rule,f,withroom):
    src=[t for t in rows if train(t.scan,f) and '?' not in t.truth]
    test=[t for t in rows if t.fold==f]
    model=Fit(src,withroom)
    by=defaultdict(list)
    for t in test:
        g=model.guess(t)
        mode,pair,both=g[0],g[-3],g[-1]
        z=dict(rule=rule,room=int(withroom),**t.copy(),known=int(t.truth in model.known),available=int('?' not in t.truth),mode=' '.join(mode[0]),pair=' '.join(pair[0]),both=' '.join(both[0]),
               base=' '.join(g[1 if withroom else 0][0]),cut_base=round(g[1 if withroom else 0][1],7),cut=round(both[1],7),joint=int('·' in t.truth),support=model.known[both[0]],
               inner=int(t.truth[1:-1]==both[0][1:-1]),start=int(t.truth[0]==both[0][0]),end=int(t.truth[-1]==both[0][-1]))
        if '?' not in t.truth and len(t.truth)>=3:by[t.scan,len(t.truth),t.truth[0],t.truth[-1]].append(t)
        yield 'prediction',z
    if rule=='mixed':return
    for group in by.values():
        for a,b in combinations(group,2):
            if a.truth==b.truth:continue
            if a.row==b.row and not(a.last<b.first or b.last<a.first):continue
            x,y=model.probs(a,a.truth)*model.probs(b,b.truth),model.probs(a,b.truth)*model.probs(b,a.truth)
            v=.5 if abs(x-y)<1e-14 else int(x>y)
            yield 'swap',dict(rule=rule,fold=f,scan=a.scan,a=a.first,b=b.first,echo=a.echo|b.echo,
                  tags=int(a.tags[0]==b.tags[0] and a.tags[-1]==b.tags[-1]),pos=int(a.pos==b.pos),known=int(a.truth in model.known and b.truth in model.known),
                  answer=v,left=' '.join(a.truth),right=' '.join(b.truth))
def main():
    import sys
    ps=edition()
    rs=valid(ps)
    new='--new' in sys.argv
    out=defaultdict(list)
    for rule in ['wide','trial','old','15','left','right','mixed']:
        data=list(cases(ps,rs,rule))
        for f in ([7] if new else range(7)):
            for mode in ([False,True] if rule=='mixed' else [False]):
                for key,z in score(data,rule,f,mode):out[key].append(z)
        print(rule,len(data),flush=True)
    for k,data in out.items():write(OUT/(('new-' if new else '')+k+'.tsv'),data)
if __name__=='__main__':main()
