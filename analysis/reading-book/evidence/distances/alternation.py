"""Count maximal strings alternating G64 and G75 without choosing the first sign."""
from .find import *
from statistics import median
def main():
    ps=book()
    pairs={t['left']:t for t in table(OUT/'place.tsv')}
    examples=[]
    for group,s,p,r in valid(ps):
        ls=r.sites
        i=0
        while i<len(ls):
            j=i+1
            while j<len(ls) and ls[j].seg==ls[i].seg and {ls[j-1].codes,ls[j].codes}=={(75,),(64,)}:j+=1
            if j-i>=4:
                a=ls[i:j]
                before=gap(ls[i-1],a[0]) if i and ls[i-1].seg==a[0].seg else ''
                after=gap(a[-1],ls[j]) if j<len(ls) and ls[j].seg==a[-1].seg else ''
                dx=[gap(t,u) for t,u in zip(a,a[1:])]
                d1=[d for t,d in zip(a,dx) if t.codes==(75,)]
                d2=[d for t,d in zip(a,dx) if t.codes==(64,)]
                examples.append(dict(sample='reserve' if s in RESERVE else 'dev',scan=s,folio=p['label'],row=r.n,
                    first=a[0].ink,last=a[-1].ink,length=len(a),start=seq(a[0]),end=seq(a[-1]),before=before,
                    internal=' '.join(map(str,dx)),after=after,split=int(before!='' and after!='' and min(before,after)>=20),
                    direction=median(d1)-median(d2),local=str(ROOT/p['source']),yale=p['yale']))
            i=j
    write(OUT/'alternation.tsv',examples)
    for k in ('dev','reserve'):
        for split in (0,1):
            t=[a for a in examples if a['sample']==k and a['split']>=split]
            print(k,split,len(t),Counter((a['start'],a['end']) for a in t),Counter((a['direction']>0)-(a['direction']<0) for a in t))
if __name__=='__main__':main()
