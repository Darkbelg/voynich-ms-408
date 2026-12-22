"""Compare the prediction for Cancer and for the historical family of Consolida names."""
from read import *
from orders import whole
def main():
    pp=pages()
    h,_,_,_=data()
    full=herbal(pp,plants())
    panel=next(r for r in rows(HERE/'contexts.tsv') if r['context']=='178/2')
    ws=set(map(int,panel['words'].split()))
    full['F169']=select(pp[178],lambda m:m.word in ws and m.kind=='line')
    oak=next(r for r in rows(HERE/'labels/register.tsv') if r['id']=='F220')
    ks=set(map(int,oak['words'].split()))
    op=seq(select(pp[181],lambda m:m.word in ks)[0])
    wanted='H103 H129 H109 H057 H019 F169 H061 H119 H086 H047 H132'.split()
    comfrey=tuple('G75 G3 G2 G87 G64 G75'.split())
    amended=comfrey[:-1]+('G54','G75')
    proposals=[comfrey,amended]
    seeds=set(proposals)
    for w in proposals:
        for i in range(3,len(w)):
            seeds.update([w[:i],w[-i:]])
    others=['G87 G3 G57 G54 G64 G75','G87 G3 G57 G63 G64 G75','G87 G4 G87']
    seeds.update(tuple(q.split()) for q in others)
    names=[tuple(q.split()) for q in ['G64 G5 G296 G75','G5 G296 G75']]
    counts=[];ink=[];near=[];contexts=[]
    maps=defaultdict(set)
    for k,ll in full.items():
        for l in ll:
            for m in l:maps[m.word].add(k)
    for style in ['strict','tips']:
        counts1=defaultdict(Counter)
        herbs=defaultdict(set)
        for scan,ll in pp.items():
            for ix,l in enumerate(ll):
                z=encode(l,style)
                for i in range(len(l)):
                    for n in range(3,min(7,len(l)-i)+1):
                        q=z[i:i+n]
                        if q not in seeds:continue
                        j=i+n;u=l[i:j]
                        mask=int(clean(u))
                        good=[k for k in sorted(maps[u[0].word]) if k in maps[u[-1].word]]
                        cuts=[r+1 for r,v in enumerate(u) if v.after]
                        modes=dict(index=whole(l,i,j,'index'),trial=whole(l,i,j,'trial'),window=1)
                        for m,a in modes.items():
                            if a and mask:
                                counts1[q,m][u[0].kind]+=1
                                herbs[q,m].update(good)
                        if not set(good)&set(wanted) and len(q)<6:continue
                        ink.append(dict(style=style,query=string(q),context=string(good),kind=l[0].kind,clean=mask,
                                 prior=string(seq(l[max(i-4,0):i])),following=string(seq(l[j:j+4])),
                                 cuts=string(map(str,cuts)),**modes,**location(u)))
                        if not mask or q not in proposals:continue
                        for r in range(max(0,ix-1),min(ix+2,len(ll))):
                            v=ll[r]
                            zz=encode(v,style)
                            nearby=[]
                            for d in range(len(v)):
                                for w in names+[op]:
                                    if len(w)+d>len(v):continue
                                    if all(b=='?' or a==b for a,b in zip(zz[d:d+len(w)],w)):
                                        nearby.append(('oak_open' if w==op else string(w))+'@'+str(v[d].ink))
                            near.append(dict(style=style,query=string(q),centre=addr(u),delta=r-ix,
                               kind=v[0].kind,nearby='|'.join(nearby),**location(v)))
                        if modes['index']:
                            units1=list(units([l],'index'))
                            j1=next(j for j,v in enumerate(units1) if u[0] in v)
                            sides=[]
                            for k in [j1-1,j1+1]:
                                sides.append(string(seq(units1[k])) if 0<=k<len(units1) else '')
                            contexts.append(dict(style=style,query=string(q),centre=addr(u),left=sides[0],right=sides[1],
                                                context=string(good),**location(l)))
        for q,m in product(sorted(seeds),['index','trial','window']):
            counter=counts1[q,m];occ=herbs[q,m]
            counts.append(dict(style=style,query=string(q),mode=m,total=sum(counter.values()),lines=counter['line'],
                labels=counter['label'],rings=counter['ring'],turned=counter['turned'],plants=len(occ&h.keys()),
                rivals=string(k for k in wanted if k in occ)))
    for f,v in [('heal',counts),('heal-ink',ink),('heal-near',near),('heal-context',contexts)]:savefile(f,v)
if __name__=='__main__':main()
