"""Test the two-group passage on f6r and f90r1 following opening-plan.md."""
from corpus import *
from pairs import selector,compare
from itertools import product
A=('G64','G57','G63')
B=('G2','G87','G63')
def main():
    pp=pages()
    h=herbal(pp,plants())
    star={f"{x['scan']}-{x['start']}":[l for l in pp[int(x['scan'])] if
        l and l[0].kind=='line' and int(x['start'])<=l[0].line<=int(x['end'])]
          for x in rows(HERE/'formulas/stars.tsv') if x['rule']=='group' and x['pooled']=='0'}
    here=next(k for k,ll in star.items() if any(m.ink==185031046 for l in ll for m in l))
    print('Starred entry',here)
    h={k:v for k,v in h.items() if k not in ('H051','H079','H083','H087','H120')}
    extras={'V38':select(pp[180],lambda m:19<=m.seg<=23),
            'F153+162':select(pp[178],lambda m:10<=m.seg<=19),here:star[here]}
    alt=('G64','G87','G63')
    search={'A':A,'B':B,'AB':A+B,'BA':B+A,'without first':A[1:]+B,
            'ring':alt,'ring-B':alt+B,'B-ring':B+alt}
    stats=[]
    cuts=[]
    for k,ll in (h|extras|{'all':[l for ls in pp.values() for l in ls if l and l[0].kind=='line']}).items():
        for name,q in search.items():
            n=len(q)
            hits=[]
            for l in ll:
                for i in range(len(l)-n+1):
                    mm=l[i:i+n]
                    if seq(mm)!=q or not all(m.certain for m in mm):continue
                    internal=[j+1 for j,m in enumerate(mm[:-1]) if m.after]
                    trial=[j+1 for j,m in enumerate(mm[:-1]) if m.trial!='none']
                    hit=dict(pattern=name,scan=mm[0].scan,row=mm[0].line,ink=addr(mm),box=boxes(mm),
                        start=int(i==0),before=int(mm[0].before),after=int(mm[-1].after),
                        cuts=' '.join(map(str,internal)),trial=' '.join(map(str,trial)),
                        complete=int(mm[0].before and mm[-1].after and internal==({6:[3],5:[2]}.get(n,[]))),
                        trial_complete=int((not i or l[i-1].trial!='none') and (mm[-1].trial!='none' or i+n==len(l))
                             and trial==({6:[3],5:[2]}.get(n,[]))),
                        before_context=addr(l[max(0,i-5):i]),after_context=addr(l[i+n:i+n+5]))
                    hits.append(hit)
                    if k=='all':cuts.append(hit)
            stats.append(dict(context=k,pattern=name,windows=len(hits),complete=sum(x['complete'] for x in hits),
                trial=sum(x['trial_complete'] for x in hits),initial=sum(x['start'] for x in hits),
                initial_complete=sum(x['start']*x['complete'] for x in hits)))
    save('opening-contexts.tsv',stats)
    save('opening-ink.tsv',cuts)
    remove={'H009','H010','H044','H063','H072','H089','H109','H118','H121','H122'}
    near=selector(h)
    parts=[]
    counts={(r['context'],r['pattern']):r['complete'] for r in stats}
    for k in ('H010','H089','H121','H072'):
        paired=[x for x in near[k] if x not in remove][:12]
        for r in ('A','ring','B','AB','ring-B'):
            parts.append(dict(id=k,part=r,complete=counts[k,r],
                 pages=sum(counts[z,r]>0 for z in h),matched=len(paired),present=sum(counts[z,r]>0 for z in paired),
                 as_many=sum(counts[z,r]>=counts[k,r] for z in paired),controls=' '.join(paired)))
    save('opening-parts.tsv',parts)
    ointment=[]
    for strict in (True,False):
        words={k:candidates(ll,'index',strict) for k,ll in (h|star|extras).items()}
        freq=Counter(q for k in h if k not in remove for q in words[k])
        for src in ('H094','H055'):
            length=lambda k:sum(map(len,h[k]))
            eligible=[k for k in h if k not in remove|{'H094','H055'} and 0.75<=length(k)/length(src)<=1.25]
            for k in [src]+sorted(eligible):
                q=min((q for q in words[k] if len(q)>=4),key=lambda q:(freq[q],-len(q),q),default=())
                ointment.append(dict(strict=int(strict),source=src,plant=k,control=int(src!=k),nominee=' '.join(q),
                    contexts=freq[q],source_ink=' / '.join(map(addr,words[k][q])),star=here,found=len(words[here][q]),
                    other_entries=sum(q in words[t] and bool(words[t][q]) for t in star if t!=here),
                    at_vessel=len(words['V38'][q]),star_ink=' / '.join(map(addr,words[here][q]))))
    save('ointment.tsv',ointment)
    def openings(ll):
        for l in ll:
            if l and l[0].kind=='line' and len(l)>=6 and all(m.certain for m in l[:6]):
                if [j for j,m in enumerate(l[:6],1) if m.after]==[3,6]:yield seq(l[:6])
    starts={k:set(openings(v)) for k,v in h.items()}
    plan=list(compare(herbal(pp,plants()),plants()))
    checks=[]
    for i,a,b,ctrl in plan:
        if i>=8:continue
        common=starts[a]&starts[b]
        checks.append(dict(a=a,b=b,both=len(common),sequences=' / '.join(' '.join(t) for t in sorted(common)),
            controls=len(ctrl),with_any=sum(bool(starts[x]&starts[y]) for x,y in ctrl)))
    save('opening-controls.tsv',checks)
if __name__=='__main__':main()
