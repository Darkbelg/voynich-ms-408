"""Exploratory challenges after inspection. Keep every comparison."""
from positions import *
def circle():
    import sys
    sys.path.insert(0,str(ROOT.parent/'grounding'))
    import study as grounding
    page=grounding.corpus([162])[162]
    counts=Counter(w.segment for w in page.values())
    selected=[w for w in page.values() if 1930<=w.y<=2360 and counts[w.segment]==1 and w.before=='start' and w.after=='end'
                   and 4<=len(w.seq)<=9 and '?' not in w.seq]
    save(RES/'band.tsv',[w.details() for w in selected])
    found=[];tables=[]
    for stage in ['fit','check']:
        for name,f in [('G7',lambda g:g=='G7'),('G3',lambda g:g=='G3'),('others',lambda g:g not in ('G3','G7'))]:
            for subset in ('star','other'):
                cases=[r for r in eligible(stage) if r.star==int(subset=='star') and f(r.marks[0]) and len(r.marks)>=5]
                for mode,allowed in modes.items():
                    yes=set();keys=set()
                    for r in cases:
                        for w in selected:
                            for size in (len(w.seq),len(w.seq)-1,len(w.seq)+1):
                                if len(r.marks)<size+1:continue
                                text=r.marks[1:size+1];d=distance(w.seq,text)
                                if d not in allowed:continue
                                yes.add((r.n,r.i));keys.add(w.r)
                                if mode=='loose':
                                    found.append(dict(stage=stage,subset=subset,initial=r.marks[0],scan=r.n,row=r.i,ink=r.ink[0],
                                        label=w.r,mode=d,actual=' '.join(text)))
                    tables.append(dict(stage=stage,subset=subset,initial=name,mode=mode,hits=len(yes),n=len(cases),keys=' '.join(map(str,sorted(keys)))))
    save(RES/'band-hits.tsv',found);save(RES/'band-counts.tsv',tables)
def pairtest():
    output=[];partners=[]
    for stage in ('fit','check'):
        for subset in ('full','remove195r36'):
            blocks=[b for b in passages(stage) if len(b)>1 and min(len(r.marks) for r in b[:2])>=25
                    and (subset=='full' or (b[0].n,b[0].i)!=(195,36))]
            for span,end in [('24',25),('rest',None)]:
                for name,group in [('G7',{'G7'}),('G3',{'G3'}),('total',{'G7','G3'}),('broad',families['broad'])]:
                    measure=lambda r:sum(g in group for g in r.marks[1:end])
                    a,b=[sum(measure(block[i]) for block in blocks) for i in [0,1]]
                    c,d=[sum(len(block[i].marks[1:end]) for block in blocks) for i in [0,1]]
                    output.append(dict(stage=stage,subset=subset,span=span,group=name,opening=a,n=c,next=b,m=d,
                        more=sum(measure(x[0])>measure(x[1]) for x in blocks),
                        less=sum(measure(x[0])<measure(x[1]) for x in blocks),pairs=len(blocks)))
            def contexts(r):
                for i in range(2,len(r.marks)-2):
                    s=r.marks[i-2:i+3]
                    if '?' not in s:yield s[2],s[:2]+s[3:]
            firstrows=[c for block in blocks for g,c in contexts(block[0]) if g=='G7']
            ref=defaultdict(Counter)
            for block in blocks:
                for g,c in contexts(block[1]):ref[g][c]+=1
            for name,count in ref.items():
                # Each pairwise chance here samples one token from each set, so a common group has no automatic advantage.
                agreements=sum(count[c] for c in firstrows)
                total=len(firstrows)*sum(count.values())
                partners.append(dict(stage=stage,subset=subset,other=name,first=len(firstrows),second=sum(count.values()),
                                 pairs=agreements,total=total,rate=round(agreements/total,6) if total else ''))
    save(RES/'paired-rows.tsv',output);save(RES/'surroundings.tsv',partners)
if __name__=='__main__':circle();pairtest()
