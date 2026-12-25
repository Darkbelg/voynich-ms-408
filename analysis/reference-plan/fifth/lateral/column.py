"""Exploratory screen chosen after the f37v observation. Compare each column across adjacent lines."""
from order import *
def rows(s,mode):
    return [(line[0].line,list(c.units([line],mode))) for line in book[s] if line and line[0].kind=='line' and line[0].seg<900]
def clear(g):return len(g)>=4 and all(m.certain for m in g)
def key(g):return c.seq(g,False)
def show(g):return ' '.join(c.seq(g,True))
def candidate(g):
    if key(g)[-1]!='G75':return ()
    return key(g)[:-1]+('G64','G75')
def outside(s,t):return not (block[s]==block[t])
results=[];counts=[];focus=[]
for mode in ('index','trial'):
    byscan={s:rows(s,mode) for s in range(3,207)}
    allheads=defaultdict(list)
    for t,trows in byscan.items():
        if not trows or trows[0][0]!=1:continue
        one=trows[0][1][0]
        if clear(one):allheads[key(one)].append((t,one))
    for pos in ('noninitial','third','first'):
        for qt in ('f1r','otherplants','other'):
            tally=Counter()
            for s,srows in byscan.items():
                if qt!=('f1r' if s==3 else 'otherplants' if 4<=s<=113 else 'other'):continue
                for (i,u),(j,v) in zip(srows,srows[1:]):
                    if i+1!=j:continue
                    for p,(x,y) in enumerate(zip(u,v),1):
                        if pos=='noninitial' and p==1 or pos=='third' and p!=3 or pos=='first' and p!=1:continue
                        if not clear(x) or not clear(y):continue
                        tally['pairs']+=1
                        if not candidate(x):continue
                        tally['ends']+=1
                        heads=[(t,g) for t,g in allheads[candidate(x)] if outside(s,t)]
                        if not heads: continue
                        tally['has_expansion']+=1
                        if len(heads)>=2:tally['two']+=1
                        hits=0
                        for t,g in heads:
                            for q,w in byscan[t][1:]:
                                z=w[0]
                                if s==3 and pos=='third':
                                    focus.append(dict(mode=mode,target=t,line=q,reference=c.addr(g),later=c.addr(z),later_box=c.boxes(z),proposal=show(y),visible=show(z),match=int(clear(z) and key(y)==key(z))))
                                if clear(z) and key(y)==key(z):
                                    hits+=1
                                    results.append(dict(mode=mode,category=qt,column=p,study=pos,source=s,first=c.addr(x),first_box=c.boxes(x),second=c.addr(y),second_box=c.boxes(y),target=t,begin=c.addr(g),begin_box=c.boxes(g),later=c.addr(z),later_box=c.boxes(z),source_shapes=show(x)+' / '+show(y),target_shapes=show(g)+' / '+show(z)))
                        if hits:tally['returns']+=1
            counts.append(dict(mode=mode,position=pos,query=qt,**{k:tally[k] for k in ('pairs','ends','has_expansion','two','returns')}))
for name,r in [('tests',counts),('hits',results),('focus',focus)]:c.save(d/('column-'+name+'.tsv'),r)
