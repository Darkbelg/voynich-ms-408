from .base import *
def main():
    ps=edition()
    cases=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                for i in range(1,len(u)-1):
                    a,b,c=u[i-1:i+2]
                    if not all(x.codes for x in (a,b,c)) or full(b)!='G63':continue
                    dl=gap(a,b);dr=gap(b,c)
                    left,right=[p['evidence'][v.idx][0]=='space' for v in (a,b)]
                    cases.append(dict(scan=s,row=r.n,ink=b.ink,prev=a.ink,next=c.ink,pre=full(a),post=full(c),dl=dl,dr=dr,book=int(left)*2+int(right),px=int(dl>=15)*2+int(dr>=15),box=box([a,b,c])))
    write(OUT/'curl.tsv',cases)
    for k in ('any','G2','G57'):
        for j in ('G75','others'):
            ex=[r for r in cases if (r['pre']=='G75')==(j=='G75') and k in ('any',r['post'])]
            print(k,j,len(ex),Counter(t['book'] for t in ex),Counter(t['px'] for t in ex))
if __name__=='__main__':main()
