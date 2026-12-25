"""How often do two lines with the same pair pool their flanks in a third line?"""
from surround import *
from collections import defaultdict
def survey(mode,minimum,tip,edge):
    pairs=defaultdict(list); halves=defaultdict(list); freq=Counter()
    for s,ll in book.items():
        for line in ll:
            if not line or line[0].kind!='line': continue
            runs=list(c.units([line],mode))
            keys=[(c.seq(r) if tip else key(r)) if certain(r) else () for r in runs]
            for i,(l,r) in enumerate(zip(keys,keys[1:])):
                if not l or not r or len(l)<2 or len(r)<2:continue
                if edge and (len(l)!=2 or len(r)!=3 and l!=r):continue
                x=keys[i-1] if i>0 else (); y=keys[i+2][:minimum] if i+2<len(keys) else ()
                a=(line[0].line,runs[i][0].ink,x,y)
                if len(x)>=minimum and len(y)==minimum:
                    halves[l,x,y].append((s,*a,r))
                if l!=r:
                    pairs[s,l,r].append(a)
    totals=Counter(); examples=[]
    for (s,l,r),values in pairs.items():
        for i,u,x,_ in values:
            if len(x)<minimum: continue
            for j,v,_,y in values:
                if i==j or len(y)!=minimum: continue
                totals['assembled']+=1
                for t,k,f,_,_,b in halves[l,x,y]:
                    if s==t:continue
                    kind='doubled' if b==l else 'same' if b==r else 'other'
                    totals[kind]+=1
                    examples.append(dict(cuts=mode,minimum=minimum,tip=int(tip),narrow=int(edge),first=u,second=v,partner=f,kind=kind))
    return dict(cuts=mode,minimum=minimum,tip=int(tip),narrow=int(edge),**{k:totals[k] for k in ['assembled','doubled','same','other']}),examples
scores=[];matches=[]
for mode in ('index','trial'):
    for n in (3,4,5):
        for tip,edge in ((False,False),(False,True),(True,False)):
            row,ex=survey(mode,n,tip,edge)
            scores.append(row);matches+=ex
            print(row)
c.save(d/'scores.tsv',scores)
if matches:c.save(d/'matches.tsv',matches)
