"""Revisit every interior question in the G75 / unknown / G87 G3 frame."""
from ..model import *
from random import Random

folder=HERE/'completion'
guide=HERE.parents[1]/'dictionary/10-review/visual/reader-guide'
queue=HERE.parents[1]/'parallel/review/queue.tsv'

def collect():
    ps=book()
    targets=[]
    stats=defaultdict(Counter)
    for scan,rr in rows(ps).items():
        if scan in PARTS|{129,130}:continue
        for row in rr:
            if row.kind!='line' or row.bad:continue
            for i,a in enumerate(row.sites):
                if i<1 or i+2>=len(row.sites):continue
                l,r,q=row.sites[i-1],row.sites[i+1],row.sites[i+2]
                if not (l.seg==a.seg==r.seg==q.seg and (l.last,r.first,q.first)==(75,87,3)):continue
                d,e=distance(l,a,'line'),distance(a,r,'line')
                t=dict(scan=scan,row=row.n,ink=a.ink,before=d,after=e,first=l.ink,last=q.ink)
                if not a.codes:
                    targets.append(t)
                else:
                    for m,cond in [('all',True),('before_wide',20<=d<=150),('before_close',-25<=d<=6),
                                   ('before_wide_after_under20',20<=d<=150 and -25<=e<20)]:
                        if cond:stats[scan,m][a.codes]+=1
    write(folder/'targets.tsv',targets)
    selected={t['scan'] for t in targets}
    for subsample in ['train','reserved']:
        for label in ('all','before_wide','before_close','before_wide_after_under20'):
            c=sum((v for (s,m),v in stats.items() if m==label and s not in selected and (s in RESERVE)==(subsample=='reserved')),Counter())
            print(subsample,label,c[(1,)],c.total(),c.most_common(4))
    return targets

def packet(targets,folder=folder,per_target=2):
    q=[r for r in table(queue) if int(r['ink']) in {t['ink'] for t in targets}]
    assert len(q)==len(targets)
    write(folder/'selection.tsv',q)
    examples=set(t['ink'] for file in [guide/'examples.tsv',queue.parent/'late-guide/examples.tsv'] for t in table(file))
    sites=list(table(guide.parent/'symbols/current/locations.tsv'))
    key=[]
    loc=[]
    for scan,group in groupby(q,key=lambda t:int(t['scan'])):
        rng=Random(408+scan)
        gg=list(group)
        targets={r['ink'] for r in gg}
        chosen=[t for t in sites if int(t['scan'])==scan and t['word'] in {r['run'] for r in gg} and t['ink'] not in examples]
        controls=[r for r in chosen if r['status']=='form' and r['tentative']=='0' and r['code']!='G13']
        case=[r for r in chosen if r['ink'] in targets]
        assert len(case)==len(targets)
        mixed=case+rng.sample(controls,min(per_target*len(gg),len(controls)))
        rng.shuffle(mixed)
        for t in mixed:
            k=t['ink']
            key.append(dict(scan=scan,run=t['word'],ink=k,role='target' if k in targets else 'control',previous=t['code'] or '?'))
            x,y,r,b=t['box'].split()
            loc.append(dict(file=list(table(HERE/'coverage.tsv'))[scan-1]['photograph'],ink=k,left=x,top=y,right=r,bottom=b))
    write(folder/'private.tsv',key)
    write(folder/'locations.tsv',loc)
if __name__=='__main__':packet(collect())
