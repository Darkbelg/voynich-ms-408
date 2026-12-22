"""Specific tests after seeing the questions. Compare the room between the flanking boxes."""
from find import *
targets={67030002:((1,),(3,296,296,75)),69008003:((1,87),(296,296,75)),187018052:((1,),(3,75)),204001024:((1,87),(75,))}
ps=book()
segs=list(pieces(ps))
examples=[]
results=[]
for ink,(left,right) in targets.items():
    r,u,d,k=next((r,u,d,k) for r,u,w,d in segs for k,a in enumerate(u) if a.ink==ink)
    width=u[k+1].box[0]-u[k-1].box[2]
    bins=(space(d[k]),space(d[k+1]))
    f=split(r.s)
    count=defaultdict(Counter)
    for r,u,w,d in segs:
        if split(r.s) in (-1,0,f):continue
        for j,g in enumerate(w):
            if g!=left[-1]:continue
            for n in range(4):
                stop=j+n+1
                if stop>=len(w) or w[stop]!=right[0]:continue
                inside=w[j+1:stop]
                if not all(inside):continue
                whole=w[j+1-len(left):j+1]==left and w[stop:stop+len(right)]==right
                span=u[stop].box[0]-u[j].box[2]
                for scope in (['near','full'] if whole else ['near']):
                    if abs(span-width)<=8:
                        count[scope,'room'][label(inside[0]) if n==1 else f'n={n}']+=1
                        if scope=='full' and n>1:count[scope,'multiple'][','.join(map(label,inside))]+=1
                    if n==1:
                        count[scope,'single'][label(inside[0])]+=1
                        if (space(d[j+1]),space(d[stop]))==bins:
                            count[scope,'binned'][label(inside[0])]+=1
                if n==1 and whole and inside[0] in ({67030002:(296,),69008003:(4,7),187018052:(296,63,75),204001024:(64,7)}[ink]):
                    p=ps[r.s-1]
                    examples.append(dict(target=ink,scan=r.s,folio=p['label'],row=r.n,ink=u[j+1].ink,box=box([u[j+1]]),assigned=full(u[j+1]),room=span,first=u[j+1-len(left)].ink,last=u[stop+len(right)-1].ink,local=str(HERE.parents[2]/p['source']),yale=p['yale']))
    for (scope,rule),c in count.items():
        results.append(dict(target=ink,scope=scope,match=rule,target_width=width,n=c.total(),answers=' '.join(f'{k}:{v}' for k,v in c.most_common())))
assert all(Path(q['local']).is_file() for q in examples)
write(OUT/'exceptions.tsv',examples)
write(OUT/'width.tsv',results)
# Include the full comparison set on reserve to avoid selecting on the extra feature.
tests=[]
for r,u,w,d in segs:
    f=split(r.s)
    if f<0:continue
    for k,y in enumerate(w):
        if not y or k<2 or not w[k-2] or k+1==len(w) or w[k-1]!=87 or w[k+1]!=75:continue
        bins=tuple(-1 if v is None else space(v) for v in d[k-2:k+3])
        tests.append((f,w[k-2]==1,y,bins,u[k+1].box[0]-u[k-1].box[2],u[k].ink))
records=[]
for mode,cols in [('any',()),('inside',(2,3)),('three',(1,2,3)),('five',range(5))]:
    for room in (0,1):
        for flag in (True,False):
            hit=Counter(n=0,near=0,far=0,actual3=0)
            for f,is1,y,bins,width,ink in tests:
                if f or is1!=flag:continue
                nearrows=[(z,zflag) for t,zflag,z,b,w,_ in tests if t>0 and all(bins[i]==b[i] for i in cols) and (not room or abs(width-w)<=8)]
                a=Counter(z for z,zflag in nearrows)
                c=Counter(z for z,zflag in nearrows if zflag==flag)
                if a and c:
                    hit['n']+=1
                    hit['near']+=score(a,y)
                    hit['far']+=score(c,y)
                    hit['actual3']+=y==3
            records.append(dict(bins=mode,room=room,two_left='G1' if flag else 'other',**hit))
write(OUT/'reserve.tsv',records)
