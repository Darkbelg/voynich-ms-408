"""Two historical lists. Hold the proposed centre independent of either side."""
from primrose import *
def anchors(ll,mode):
    if mode!='line':return {word(u) for u in units(ll,mode) if len(u)>=3 and clean(u)}
    # Four nearest positions suffice for testing existence when the anchors have to touch.
    return {word(l[i:i+4]) for l in ll for i in range(len(l)-3) if clean(l[i:i+4])}
def test(pp):
    dr,refs,texts=landmarks(pp)
    obs=[];totals=[];known=[]
    for a,b,c,middle in [('H004','H040','H120',['stem','short','long','F007','F065']),('H049','H122','H059',['F066'])]:
        for mode in ['index','trial','line']:
            left=anchors(texts[a],mode)&anchors(texts[b],mode)
            right=anchors(texts[c],mode)
            for x in sorted(left):known.append(dict(a=a,b=b,mode=mode,reading=string(x)))
            for key in middle:
                t=names[key]
                vals=Counter()
                for s,ll in pp.items():
                    for l in ll:
                        z=word(l)
                        ids=positions(z,t)
                        if not ids:continue
                        if mode!='line':
                            u=list(units([l],mode))
                            first={id(g[0]):i for i,g in enumerate(u)}
                            last={id(g[-1]):i for i,g in enumerate(u)}
                        for i in ids:
                            j=i+len(t);m=l[i:j]
                            if not clean(m):continue
                            if mode=='line':
                                prior=[l[max(0,i-4):i]]
                                post=[l[j:j+4]]
                            else:
                                p,q=first.get(id(m[0])),last.get(id(m[-1]))
                                if p is None or q is None:continue
                                prior=u[max(0,p-2):p][::-1]
                                post=u[q+1:q+3]
                            vals['centre']+=1
                            for name,x,y in [('order',left,right),('reverse',right,left)]:
                                if any(word(g) in x and clean(g) for g in prior):vals[name+'left']+=1
                                if any(word(g) in y and clean(g) for g in post):vals[name+'right']+=1
                                for (f,g),(h,r) in product(enumerate(prior),enumerate(post)):
                                    if word(g) not in x or word(r) not in y or not clean(g+r):continue
                                    vals[name+'wide']+=1
                                    if not f+h:vals[name+'strict']+=1
                                    obs.append(dict(mode=mode,plant=key,direction=name,left=f,right=h,previous=addr(g),following=addr(r),**location(m)))
                totals.append(dict(a=a,b=b,c=c,mode=mode,key=key,code=string(t),left=len(left),right=len(right),centres=vals['centre'],
                    **{n+x:vals[n+x] for n in ('order','reverse') for x in ('left','right','strict','wide')}))
    put('left',known)
    put('trio-ink',obs,'mode plant direction left right previous following scan row ink box actual parts words tentative'.split())
    put('trios',totals)
if __name__=='__main__':test(pages())
