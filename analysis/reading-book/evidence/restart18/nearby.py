from .base import *
def main():
    data=edition()
    c=[]
    for s,rr in rows(data).items():
        if s in BAN:continue
        p=data[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for _,u in groupby(r.sites,key=lambda a:a.seg):
                u=list(u)
                w=[full(a) for a in u]
                for i in range(len(u)-2):
                    if i and gap(u[i-1],u[i])<15:continue
                    kind=''
                    if w[i]=='G87' and w[i+1].startswith('G3') and w[i+2]=='G57+G8+G8+G9' and (i+3==len(u) or gap(u[i+2],u[i+3])>=15):kind='ring'
                    if w[i:i+3]==['G63','G57+G8+G8+G9','G2'] and gap(u[i+1],u[i+2])>=15:kind='curl'
                    if kind and all(a.codes for a in u[i:i+3]):
                        c.append(dict(kind=kind,scan=s,row=r.n,ink=u[i].ink,word=text(w[i:i+3]),gap=gap(u[i],u[i+1]),box=box(u[i:i+3])))
    write(OUT/'nearby.tsv',c)
    for name in ['ring','curl']:
        l=[(x['gap'],x['ink']) for x in c if x['kind']==name]
        print(name,len(l),sum(x>=15 for x,y in l),sorted(l,reverse=True)[:11])
if __name__=='__main__':main()
