from diagram import *
def material(pp):
    spokes=[r for r in rows(ROOT/'analysis/sky/scan-126/crops/coordinates.csv') if r['region']=='spoke']
    assert len(spokes)==28
    z=[[m for l in pp[126] for m in l if m.seg==j] for j in range(51,79)]
    assert all(w and w[0].kind=='label' for w in z)
    groups=defaultdict(list)
    data=[]
    for i,w in enumerate(z):
        r=spokes[i]
        x=int(r['tip_x_approx']);y=int(r['tip_y_approx'])
        def angle(x,y):
            return math.degrees(math.atan2(x-1881,1742-y))%360
        a,b,c,d=map(int,boxes(w).split())
        start=angle(x,y);mid=angle((a+c)/2,(b+d)/2)
        off=(mid-start+180)%360-180
        data.append(dict(slot=i+1,seg=w[0].seg,crop=r['file'],tip=f'{x} {y}',radius=round(math.hypot(x-1881,y-1742)),
            angle=round(start,2),writing_angle=round(mid,2),deviation=round(off,2),box=boxes(w),
            ink=addr(w),forms=' '.join(seq(w)),n=len(w),index=len(list(units([w]))),trial=len(list(units([w],'trial'))),
            uncertain=addr([m for m in w if not m.certain])))
        if all(m.certain for m in w):groups[seq(w)].append(i+1)
    out('circle',data)
    for strict in (1,0):
        pool=defaultdict(list)
        for w,g in groups.items():
            f=w if strict else tuple(re.sub('[a-z]$','',q.split('.')[0]) for q in w)
            pool[f].extend(g)
        sets=[tuple(g) for g in pool.values() if len(g)>=2]
        assert sets==[(3,4,20),(5,8),(10,18),(14,21,25)],sets
    return [seq(w) if all(m.certain for m in w) else () for w in z]
A=(3,4,20)
B=(14,21,25)
C=(5,8)
E=(10,18)
def orbit():
    for start,d in itertools.product(range(1,29),(1,-1)):
        yield start,d,{k:(start-1+(k-1)*d)%28+1 for k in range(1,29)}
def inverse(o):return {j:i for i,j in o.items()}
def same(x):return len(set(x))==1 and all(v is not None for v in x)
def display(x):return ' '.join('?' if v is None else str(v) for v in x)
def numeric():
    h=list(rows(HERE/'stations-c/stations.tsv'))
    data=[]
    for field in ('stars','naw_first','setting_interval_days','half','sun_season','split','red_description','weekday','week','odd'):
        for start,d,o in orbit():
            def at(j):
                i=o[j]
                if field=='weekday':return (i-1)%7+1
                if field=='week':return (i-1)//7+1
                if field=='odd':return i%2
                t=h[i-1][field]
                return int(t) if t.isdigit() else None if t=='?' else t
            a,b,c,e=[[at(i) for i in g] for g in (A,B,C,E)]
            eq=same(a) and same(b)
            number=field in ('stars','naw_first','setting_interval_days')
            data.append(dict(field=field,start=start,step=d,train=int(same(c))+int(same(e)),C=display(c),E=display(e),
                A=display(a),B=display(b),sameA=int(same(a)),sameB=int(same(b)),both=int(eq),
                distinct=int(eq and a[0]!=b[0]),literal=int(eq and a[0]==4 and b[0]==5),
                plus=int(eq and number and b[0]-a[0]==1),
                either=int(eq and number and abs(b[0]-a[0])==1),
                a_hits=a.count(4),b_hits=b.count(5),literal_hits=a.count(4)+b.count(5)))
    out('number',data)
    summary=[]
    for field,g in itertools.groupby(data,key=lambda x:x['field']):
        rr=list(g)
        best=max(x['train'] for x in rr)
        top=[x for x in rr if x['train']==best]
        summary.append(dict(field=field,best_train=best,selected=len(top),
            test_distinct=sum(x['distinct'] for x in top),
            **{k:sum(x[k] for x in rr) for k in ('sameA','sameB','both','distinct','literal','plus','either')},
            best_literal=max(x['literal_hits'] for x in rr)))
    out('number-summary',summary)
def slices(w):
    return {w[i:j] for i in range(len(w)) for j in range(i+2,len(w)+1)}
def compound(a,b,c):
    if not (a and b and c):return []
    x,y=slices(a),slices(b)
    hits=[]
    for i in range(len(c)):
        for j in range(i+2,len(c)-1):
            for k in range(j,len(c)-1):
                for l in range(k+2,len(c)+1):
                    for left,right in ((c[i:j],c[k:l]),(c[k:l],c[i:j])):
                        if left in x-y and right in y-x:
                            hits.append((' '.join(left)+' / '+' '.join(right),int(i==0 and j==k and l==len(c))))
    return hits
def same_edge(words,size,side):
    if not words or not all(len(w)>=size for w in words):return ()
    sts={w[:size] if side=='first' else w[-size:] for w in words}
    return next(iter(sts)) if len(sts)==1 else ()
def actions(z):
    data=[];pp=[]
    for start,d,o in orbit():
        at=inverse(o)
        def w(s):return z[at[s]-1]
        q=compound(w(9),w(10),w(19))
        for side in ('first','last'):
            one=same_edge([w(k) for k in range(22,26)],2,side)
            two=same_edge([w(26),w(27)],2,side)
            separate=int(len({w(k) for k in range(22,28)})==6 and all(len(w(k))>2 for k in range(22,28)))
            p=same_edge([w(22),w(23)],2,side)
            t=same_edge([w(22),w(23)],2,'first' if side=='last' else 'last')
            heal=int(bool(p and t and min(len(w(22)),len(w(23)))>=4))
            r=same_edge([w(4),w(18)],2,side)
            data.append(dict(start=start,step=d,side=side,nine=at[9],ten=at[10],nineteen=at[19],
               overlap=len(q),full=sum(s for a,s in q),labels=' | '.join(a for a,s in q),
               red=' '.join(r),red_elsewhere=sum(r in slices(x) for x in z)-2 if r else '',
               first_six=display([at[k] for k in range(22,28)]),sad=' '.join(one),fargh=' '.join(two),
               distinct=separate,both=int(bool(one and two and one!=two and separate)),
               parallel=heal,identical=int(bool(heal and w(22)==w(23))),
               healing=int(bool(heal and same_edge([w(j) for j in (14,22,23,27)],2,side))),
               open=' '.join(p),close=' '.join(t)))
    out('actions',data)
    for i,j,k in itertools.permutations(range(28),3):
        q=compound(z[i],z[j],z[k])
        pp.append(dict(a=i+1,b=j+1,compound=k+1,readable=int(bool(z[i] and z[j] and z[k])),
            match=int(bool(q)),full=int(any(s for a,s in q))))
    out('other-triples',pp)
    print('pairs',sum(x['match'] for x in pp),sum(x['full'] for x in pp),len(pp))
    print('hits',Counter(k for x in data for k in ['both','parallel','identical','healing','red','overlap','full'] if x[k]))
if __name__=='__main__':
    pp=pages()
    z=material(pp)
    numeric()
    actions(z)
