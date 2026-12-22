from seven import *
import math
sectors=['Saturn','2','Jupiter','4','Venus','Mercury','Sun','Moon','9','10','Mars','12']
def targets(labels,bands):
    def angle(x,y,r,b):return math.atan2(y+b-2920,x+r-14020)
    angles={p:angle(*map(int,boxes(labels[130,p]).split())) for p in order}
    def near(m):
        a=angle(*m.box)
        return min(angles,key=lambda p:abs(math.remainder(angles[p]-a,2*math.pi)))
    for b in [3,2,4,1]:
        ll=bands['Cancer',b]
        yield 'band'+str(b),near,ll,121,130
    # Radial paragraphs and face lines share a centre but are separate inscriptions.
    pp=pages()
    texts={l[0].seg:l for l in pp[121] if 81<=l[0].seg<=131}
    faces=[127,131,85,89,93,97,101,105,109,113,118,123]
    pars=[[124,125],[128,129,130],[81,82,83],[86,87,88],[90,91],[94,95],
          [98,99],[102,103],[106,107,108],[110,111,112],[114,115,116],[119,120,121,122]]
    lookup={i:p for p,ix in zip(sectors,pars) for i in ix}
    lookup.update(zip(faces,sectors))
    assert set(lookup)|set(spots[121])==set(texts)
    for k,ids in [('paragraph',sum(pars,[])),('face',faces)]:
        yield k,lambda m:lookup[m.seg],[texts[i] for i in ids],130,121
def main():
    h,t,bands,labels=data()
    details=[];null=[];blocks=[];checks=[]
    for field,near,ll,first,second in targets(labels,bands):
        for l in ll:blocks.append(dict(field=field,start=near(l[0]),end=near(l[-1]),**location(l)))
        for alt,expanded in product([0,1],[0,1]):
            par=dict(field=field,amend=alt,expanded=expanded)
            def letters(u):return (stretch if expanded else seq)(amended(u) if alt else u)
            text={(s,p):letters(u) for (s,p),u in labels.items()}
            pool=defaultdict(list)
            maxlen=max(len(w) for w in text.values())*2
            for l in ll:
                v=[(c,m) for m in l for c in letters([m])]
                for i in range(len(v)-2):
                    for j in range(i+3,min(len(v),i+maxlen)+1):
                        z=tuple(c for c,m in v[i:j])
                        a,b=v[i][1],v[j-1][1]
                        u=l[l.index(a):l.index(b)+1]
                        if clean(u):pool[z].append((near(a),near(b),i,u))
            counts=Counter()
            for a,b in product(order,repeat=2):
                x,y=text[first,a],text[second,b]
                for i in range(3,len(x)+1):
                    for j in ([0]+list(range(2,len(y))) if i<len(x) else [0]):
                        w=x[:i]+(y[-j:] if j else ())
                        for p,q,off,u in pool[w]:
                            if j or a==b:
                                details.append(dict(**par,source=a,partner=b,initial=i,ending=j,codes=string(w),start=p,end=q,
                                   aligned=int(p==b),same=int(a==b),offset=off,in_label=int(any(w==z[n:n+len(w)] for z in [x,y] for n in range(len(z)))),**location(u)))
                            if p!=b:continue
                            for name in (['combined'] if j else ['opening']):
                                counts[name,a,b]=max(counts[name,a,b],len(w))
            for name in ['combined','opening']:
                def score(names):
                    v=[counts[name,a,b] for a,b in zip(names,order)]
                    return (max(v),sum(x>0 for x in v),sum(v))
                primary=score(order)
                hist=Counter(map(score,permutations(order)))
                null.append(dict(**par,type=name,longest=primary[0],partners=primary[1],total=primary[2],trials=sum(hist.values()),
                    length_ge=sum(v for k,v in hist.items() if k[0]>=primary[0]),partners_ge=sum(v for k,v in hist.items() if k[1]>=primary[1]),
                    total_ge=sum(v for k,v in hist.items() if k[2]>=primary[2])))
                for a,b in product(order,repeat=2):
                    checks.append(dict(**par,type=name,first=a,second=b,best=counts[name,a,b]))
    for k,items in [('near',details),('near-rows',blocks),('near-scores',checks),('near-controls',null)]:
        save(D/(k+'.tsv'),items)
if __name__=='__main__':main()
