"""Look up the f51r candidate without cutting at trial boundaries."""
from .predict import *
def main():
    data=[]
    for r in valid(edition()):
        for _,grp in groupby(r.sites,key=lambda a:a.seg):
            u=list(grp)
            f=list(map(form,u))
            for i,a in enumerate(u):
                for q in ['75 3 2 87 54','75 3 2 87','3 2 87 54','87 7 2 296 75']:
                    n=len(q.split())
                    if f[i:i+n]!=q.split():continue
                    data.append(dict(pattern=q,scan=r.s,row=r.n,first=a.ink,last=u[i+n-1].ink,box=box(u[i:i+n]),
                        before=gap(u[i-1],a) if i else '',after=gap(u[i+n-1],u[i+n]) if i+n<len(u) else '',
                        gaps=' '.join(str(gap(x,y)) for x,y in zip(u[i:i+n-1],u[i+1:i+n])),prior=a.reason or '-'))
    write(OUT/'contexts.tsv',data)
    for k in sorted(set(t['pattern'] for t in data)):
        a=[t for t in data if t['pattern']==k and t['scan'] not in LEAVES]
        print(k,len(a),Counter(t['prior'] for t in a),sum(all(int(g)<15 for g in t['gaps'].split()) for t in a),sum(int(t['gaps'].split()[0])>=15 for t in a))
if __name__=='__main__':main()
