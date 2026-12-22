"""Identify the recurring core, and test the qualifier comparison exactly."""
from echo import *
head=small[:2]
def third(pp):
    known={87,88,98,112,126}
    found=[];results=[];hits=[];triples=[];subset=[]
    captions={int(x['scan']):x['folio'] for x in plants().values()}
    covered=set()
    for k,ll in herbal(pp,plants()).items():
        panel=tuple(l[0].ink for l in ll)
        if panel in covered:continue
        covered.add(panel)
        for mode in ('index','trial'):
            w=[code(u) for u in units(ll,mode) if ok(u)]
            raw=[code(l[i:i+2]) for l in ll for i in range(len(l)-1) if ok(l[i:i+2])]
            results.append(dict(mode=mode,id=k,scan=ll[0][0].scan,named=plants()[k].get('name',''),anywhere=raw.count(head),
                only=w.count(head),initial=sum(q[:2]==head for q in w),cross=w.count(small),tall=w.count(flower)))
    for mode in ('index','trial'):
        alts=defaultdict(Counter)
        for s,ll in pp.items():
            for l in ll:
                w=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in w]
                if mode=='index':
                    q=code(l)
                    for a,b in [(flower,small),(small,flower)]:
                        for i in range(len(q)-6):
                            if q[i:i+7]==a+b and ok(l[i:i+7]):
                                found.append(dict(known=int(s in known),order='tall' if a==flower else 'cross',
                                    separate=int(l[i].before and l[i+len(a)-1].after and l[i+6].after),
                                    next=string(q[i+7:i+11]),**loc(l[i:i+7])))
                for i,k in enumerate(z):
                    if s not in known and len(k)>=3:
                        if k[-1]=='G54':alts[k[:-1]]['cross']+=1
                        if len(k)>=4 and k[-2:]==('G3','G75'):alts[k[:-2]]['tall']+=1
                    if i+1<len(w) and s not in known:
                        for a,b in [(k,z[i+1]),(z[i+1],k)]:
                            if len(a)>=3 and a[-1]=='G54' and b==a[:-1]+('G3','G75'):
                                hits.append(dict(mode=mode,stem=string(a[:-1]),same=int(a[-3:-1]==head),order='cross' if k==a else 'tall',**locations(w[i:i+2])))
                    if k[:2]!=head or (i and z[i-1][:2]==head):continue
                    j=i+1
                    while j<len(w) and z[j][:2]==head:j+=1
                    if j-i>=2:
                        triples.append(dict(mode=mode,number=j-i,known=int(s in known),
                               endings=' / '.join(string(x[2:]) for x in z[i:j]),**locations(w[i:j])))
        for a,b in alts.items():
            if b['tall'] and b['cross']:
                subset.append(dict(mode=mode,base=string(a),cross=b['cross'],tall=b['tall'],same=int(a[-2:]==head)))
    store('neighbouring',found);store('varieties',hits,['mode','stem','same','order','lines','scan','row','kind','ink','box','actual','expanded','words','tentative'])
    store('qualifiers',subset);store('plant-openings',results);store('successive',triples)
if __name__=='__main__':third(pages())
