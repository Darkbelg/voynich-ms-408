"""Exploratory tests for the five-guide match and spacing of tall forms."""
from labels import *
def main():
    pages=collect()
    label=pages[162][16231001].seq
    byprefix=[];rowsout=[]
    for group,ns in [('body',list(range(3,114))),('stars',list(range(183,202))+[204,205]),
                ('all',sorted(pages))]:
        for n in ns:
            segments=defaultdict(list)
            for w in pages[n].values():
                segments[w.segment].extend((g,w,item) for g,item in zip(w.seq,w.items))
            for seg,s in segments.items():
                for j in range(1,len(s)-4):
                    if any(s[k][1].r-s[k-1][1].r not in (0,1) for k in range(j,j+5)):continue
                    y=tuple(g for g,w,m in s[j:j+5])
                    l=s[j-1][0]
                    if '?' in y or l=='?':continue
                    rowsout.append((group,n,seg,l,y))
        # Equal length and ascertainment across all five comparisons.
        for k in range(6):
            sub=[(n,g,t) for tag,n,i,g,t in rowsout if tag==group and t[:k]==label[:k]]
            for cond,match in [('G7',lambda g:g=='G7'),('G3',lambda g:g=='G3'),('others',lambda g:g not in ('G7','G3'))]:
                selected=[(n,t) for n,g,t in sub if match(g)]
                byprefix.append(dict(group=group,prefix=k,initial=cond,full=sum(t==label for n,t in selected),
                                     eligible=len(selected),scans=len({n for n,t in selected if t==label})))
    save(RES/'prefix.tsv',byprefix)
    stats=[]
    for g in ('G7','G3'):
        v=[x for x in read(RES/'votes.tsv') if x['current']==g]
        for kind in ('all','1','0'):
            sub=[x for x in v if kind=='all' or x['star']==kind]
            wide=sum(x['gap_a']==x['gap_b']=='wide' for x in sub)
            tight=sum(x['gap_a']==x['gap_b']=='tight' for x in sub)
            stats.append(dict(group=g,star=kind,total=len(sub),both_wide=wide,both_tight=tight,other=len(sub)-wide-tight))
    save(RES/'spacing.tsv',stats)
    totals=[]
    for stage in ('fit','check'):
        for name,f in list(families.items())+[('G3',{'G3'})]:
            for subset in ('all','star','unstar'):
                rs=[r for r in eligible(stage) if r.star==int(subset=='star') or subset=='all']
                for slot in ('first','inside'):
                    hist=Counter()
                    for r in rs:
                        for i,c in enumerate(r.marks):
                            if (i==0)!=(slot=='first') or c not in f or i+4>len(r.marks):continue
                            hist[r.marks[i+1:i+4]]+=1
                    for t,num in hist.most_common():
                        totals.append(dict(stage=stage,name=name,subset=subset,slot=slot,following=' '.join(t),hits=num,n=hist.total()))
    save(RES/'following.tsv',totals)
if __name__=='__main__':main()
