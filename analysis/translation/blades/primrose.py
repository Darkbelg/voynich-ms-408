from neck import *
U=('G1','G87','G4','G75')
W=U[:3]+('G296','G75')
names=dict(stem=T,short=J,long=K,dark=Y,longdark=Z,hook=('G87','G3','G57','G63'),one=U,extra=W,stem2=('G87','G3','G57','G54','G75'),
    F007=('*','G57','G63','G75'),F065=tuple('G87 G3 G87 G63 G5 G87 G63'.split()),
    F066=tuple('G87 G7 G87 G54 G87 G54 G13'.split()))
pairs={'poultice':(T,A),'last':(CROSS[0],T),'cuplast':(CROSS[1],T),'darkpair':(T,Y),'longpair':(T,Z)}
targets='H025 H103 H109 H117 H076 H077 H101 H118 H119 F007 F010 F047 F058 F065 F139 F160 F194 F198'.split()
def landmarks(pp):
    v=inkdict(pp)
    dr={r['id']:r for r in rows(HERE/'drawings.tsv')}
    refs={r['id']:r for r in rows(HERE/'labels/register.tsv')}
    sh=shelves(pp);h=herbal(pp,plants())
    allp={}
    for r in rows(HERE/'contexts.tsv'):
        if not r['drawings'].startswith('F'):continue
        ww=set(map(int,r['words'].split()))
        allp[r['context']]=select(pp[int(r['scan'])],lambda m:m.word in ww and m.kind=='line')
    texts=h|sh|allp
    for k,r in refs.items():
        if r['words']:
            mm=sum([v[int(w)] for w in r['words'].split()],[])
            texts[k]=[mm]
            if k=='F066':names[k]=word(mm)
            if k=='F065':assert word(mm)==names[k]
        if k not in ('F160','F198'):continue
        l,t,e,b=map(int,r['box'].split())
        vals=[g for g in allp[dr[k]['context']] if any((m.box[1]+m.box[3])/2>b for m in g)]
        texts[k+'below']=vals[:2]
        texts[k+'width']=select(vals[:2],lambda m:l<=(m.box[0]+m.box[2])/2<=e)
    return dr,refs,texts
def positions(z,t):
    if '*' not in t:return span(z,t)
    return [i for i in range(len(z)-len(t)+1) if z[i+1:i+len(t)]==t[1:]]
def walk(ll,mode):
    for l in ll:
        z=word(l)
        u=list(units([l],mode))
        starts={id(v[0]):i for i,v in enumerate(u)}
        ends={id(v[-1]):i for i,v in enumerate(u)}
        for name,value in (names|{p:a+b for p,(a,b) in pairs.items()}).items():
            for i in positions(z,value):
                a=l[i:i+len(value)]
                if mode!='line':
                    p=starts.get(id(a[0]));q=ends.get(id(a[-1]))
                    if p is None or q is None:continue
                    if name in pairs:
                        if q!=p+1 or len(u[p])!=len(pairs[name][0]):continue
                    elif name in ('F065','F066'):pass
                    elif q!=p:continue
                yield name,a
def study(pp):
    dr,refs,texts=landmarks(pp)
    rr=[];locs=[];sub=[]
    for mode in ['index','trial','line']:
        by={}
        for place,ll in texts.items():
            n=Counter()
            for name,a in walk(ll,mode):
                if clean(a):n[name]+=1
                locs.append(dict(place=place,mode=mode,name=name,ok=int(clean(a)),**location(a)))
            row=dict(mode=mode,place=place,groups=sum(len(l) for l in ll),**{k:n[k] for k in list(names)+list(pairs)})
            rr.append(row);by[place]=row
        for k in targets:
            for x in ([k] if k.startswith('H') else [k]+dr[k]['vessels'].split()+[dr[k]['context']]+([k+'below',k+'width'] if k in ['F160','F198'] else [])):
                sub.append(dict(id=k,**by.get(x,dict(mode=mode,place=x,groups='missing'))))
    put('passages',rr);put('ink',locs);put('targets',sub)
if __name__=='__main__':study(pages())
