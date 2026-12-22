"""All exact doubled pairs and one-site questions, ignoring boundaries."""
from .test import *
from .prepare import prepare,SAMPLES
ARC=(57,8,8,9)
TARGET=((64,),ARC)*2
def collect_twins(ps):
    for g,s,p,r in valid(ps):
        ls=r.sites
        for i in range(len(ls)-3):
            m=ls[i:i+4]
            if m[0].seg!=m[-1].seg:continue
            val=tuple(t.codes for t in m)
            diff=[j for j in range(4) if not val[j]]
            if any(a and a!=b for a,b in zip(val,TARGET)) or len(diff)>1:continue
            left=bool(i and ls[i-1].seg==m[0].seg)
            right=i+4<len(ls) and ls[i+4].seg==m[0].seg
            def span(x):return ' '.join(map(str,x.box))
            yield dict(scan=s,folio=p['label'],row=r.n,first=m[0].ink,last=m[3].ink,ink=' '.join(str(t.ink) for t in m),
                prior=ls[i-1].ink if left else '',next=ls[i+4].ink if right else '',missing=m[diff[0]].ink if diff else '',
                raw=' '.join(full(t) for t in m),gaps=' '.join(map(str,([gap(ls[i-1],m[0])] if left else ['edge'])+[gap(a,b) for a,b in zip(m,m[1:])]+([gap(m[3],ls[i+4])] if right else ['edge']))),
                first_box=span(m[0]),last_box=span(m[3]),start=ls[max(0,i-2)].ink,end=ls[min(i+5,len(ls)-1)].ink)
def main():
    a=list(collect_twins(book()))
    write(OUT/'doubles.tsv',a)
    for t in a:print(t['scan'],t['row'],t['first'],t['gaps'],t['missing'],t['raw'] if t['missing'] else '')
if __name__=='__main__':main()

