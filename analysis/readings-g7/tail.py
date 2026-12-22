"""Follow up the specific alternation seen in the outlier, f111r line 36."""
from positions import *
def main():
    variants=[('exact',[('G2',)]),('bridge',[('G2',),('G5',),('G296','G296')])]
    counts=[];details=[];pairs=[]
    for stage in ['fit','check']:
        blocks=[b for b in passages(stage) if b[0].leaf!='111' and len(b)>=2]
        pool=[r for r in eligible(stage) if r.leaf!='111']
        for mode,heads in variants:
            def hits(r,g):
                return [j for j,m in enumerate(r.marks) if m==g and any(r.marks[j+1:j+len(h)+4]==h+('G296','G64','G75') for h in heads)]
            for star in (1,0):
                for g in ('G7','G3'):
                    subset=[r for r in pool if r.star==star]
                    seen=[(r,j) for r in subset for j in hits(r,g)]
                    for r,j in seen:
                        details.append(dict(stage=stage,mode=mode,star=star,initial=g,scan=r.n,row=r.i,position=j+1,ink=r.ink[j]))
                    counts.append(dict(stage=stage,mode=mode,star=star,initial=g,occurrences=len(seen),
                        rows=len({(r.n,r.i) for r,j in seen}),leaves=len({r.leaf for r,j in seen}),total=len(subset),
                        opportunities=sum(sum(m==g for m in r.marks[:-4]) for r in subset)))
            for n in sorted({b[0].n for b in blocks}):
                sub=[b for b in blocks if b[0].n==n]
                for i,b in enumerate(sub):
                    if len(sub)<2 or not hits(b[0],'G7'):continue
                    other=sub[(i+1)%len(sub)][1]
                    pairs.append(dict(stage=stage,mode=mode,scan=n,opening=b[0].i,nextrow=b[1].i,other=other.i,
                         yes=int(bool(hits(b[1],'G3'))),control=int(bool(hits(other,'G3')))))
    save(RES/'tail.tsv',counts);save(RES/'tail-hits.tsv',details);save(RES/'tail-pairs.tsv',pairs)
    print(Counter((r['stage'],r['mode'],r['yes'],r['control']) for r in pairs))
if __name__=='__main__':main()
