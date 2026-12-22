"""Restrict alternate contexts to the same eligibility as the two five-place runs."""
from .swap import A,B
from .base import *
def main():
    ps=edition()
    out=[]
    for order,z,k in [('AB',A+B,3),('BA',B+A,2)]:
        for s,rr in rows(ps).items():
            if s in BAN or not 3<=s<=206:continue
            for r in rr:
                if not eligible(r,ps[s-1]):continue
                for _,segment in groupby(r.sites,key=lambda a:a.seg):
                    u=list(segment)
                    for i in range(len(u)-4):
                        q=u[i:i+5]
                        w=list(map(full,q))
                        if w[k-1:k+1]!=z[k-1:k+1] or not all(a.codes for a in q):continue
                        d=[gap(a,b) for a,b in pairwise(q)]
                        out.append(dict(order=order,scan=s,row=r.n,ink=q[0].ink,exact=int(w==z),box=box(q),gaps=text(map(str,d)),wins=int(d[k-1]>max(d[:k-1]+d[k:])),wide=int(d[k-1]>=15)))
    write(OUT/'matched.tsv',out)
    for order in ['AB','BA']:
        case={t['scan'] for t in out if t['order']==order and t['exact']}
        for subset in ('all','same scans'):
            for exact in [1,0]:
                a=[t for t in out if t['order']==order and t['exact']==exact and (subset=='all' or t['scan'] in case)]
                print(order,subset,exact,len(a),sum(t['wins'] for t in a),sum(t['wide'] for t in a),len(set(t['scan'] for t in a)))
if __name__=='__main__':main()
