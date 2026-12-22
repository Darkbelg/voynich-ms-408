from common import *
from orders import whole
def main():
    pp=pages()
    queries={p+str(s):next(l for l in pp[s] if l[0].line==n) for s,v in spots.items() for p,n in zip(order,v)}
    queries['paragraph']=next(l for l in pp[121] if l[0].seg==81)[3:9]
    focus=['Venus121','Mercury130','paragraph']
    results=[];hits=[];close=[]
    for strict in [1,0]:
        table=defaultdict(list)
        for k,u in queries.items():table[seq(u,strict)].append(k)
        lengths=set(map(len,table))
        found=defaultdict(list)
        for s,ll in pp.items():
            for n,l in enumerate(ll):
                text=seq(l,strict)
                for i in range(len(text)):
                    for length in sorted(lengths):
                        j=i+length
                        if j>len(l):break
                        q=text[i:j]
                        if q not in table:continue
                        u=l[i:j]
                        for k in table[q]:
                            hits.append(dict(strict=strict,query=k,context=l[0].kind,**location(u),
                                left=string(text[max(0,i-5):i]),right=string(text[j:j+5]),
                                unit=whole(l,i,j,'index'),trial=whole(l,i,j,'trial')))
                            if s not in (121,130) and clean(u):found[k].append((s,n,u))
        for a,b in combinations(queries,2):
            pairs=[(s,abs(n-m),v,w) for s,n,v in found[a] for t,m,w in found[b] if s==t]
            results.append(dict(strict=strict,focus=int(a in focus and b in focus),a=a,b=b,total_a=len(found[a]),total_b=len(found[b]),
                overlaps=string(map(str,sorted({s for s,n,v,w in pairs}))),close=sum(n<=3 for s,n,v,w in pairs)))
            for s,n,v,w in pairs:
                if n>3:continue
                close.append(dict(strict=strict,a=a,b=b,scan=s,distance=n,ink1=addr(v),ink2=addr(w),box1=boxes(v),box2=boxes(w)))
    save(D/'reserve.tsv',results)
    save(D/'reserve-ink.tsv',hits)
    save(D/'reserve-near.tsv',close,'strict a b scan distance ink1 ink2 box1 box2'.split())
if __name__=='__main__':main()
