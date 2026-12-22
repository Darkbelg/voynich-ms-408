"""From analysis/reading-book run python3 -m evidence.pocketorder.test [--reserve]."""
import sys
from collections import Counter, defaultdict
from itertools import combinations, groupby
from math import sqrt
from statistics import mean
from types import SimpleNamespace
from ..model import book, rows, write, table, HERE, RESERVE, PARTS

OUT = HERE / 'pocketorder'
TARGET = (64, 75)
POSITIONS = ('opening', 'middle', 'final')


def entries(rr):
    block = []
    left = True
    for r in rr:
        block.append(r)
        if r.end or not r.next:
            if (left and r.end and len(block) > 1 and
                    all(t.kind == 'line' and not t.unsure and not t.bad for t in block)):
                yield block
            left = r.end and not r.bad and not r.unsure and bool(r.next)
            block = []


def groups(p, row):
    for _, fragment in groupby(row.sites, key=lambda a: a.seg):
        sites = list(fragment)
        cuts = [i+1 for i,a in enumerate(sites[:-1]) if p['evidence'][a.idx][0]=='space']
        for k, (i,j) in enumerate(zip(cuts, cuts[1:])):
            g = sites[i:j]
            if min(i, j-i, len(sites)-j)<2 or not all(a.codes for a in g+[sites[j]]):
                continue
            prefix = [a.last for a in g[:-2]]
            before = prefix[-1] if prefix else 0
            while prefix and prefix[-1]==296:
                prefix.pop()
            shaft = (prefix[-1] if prefix else 0, len(g)-2-len(prefix))
            after = sites[j].first
            following = ()
            if k+2 < len(cuts):
                h = sites[j:cuts[k+2]]
                if all(a.codes for a in h):
                    following = tuple(a.codes for a in h)
            bounds = [op(a.box[z] for a in g) for z,op in enumerate((min,min,max,max))]
            yield SimpleNamespace(pair=(g[-2].last,g[-1].first if len(g[-1].codes)==1 else g[-1].codes), before=before, shaft=shaft,
                                  after=after, following=following, gap=sites[j].box[0]-g[-1].box[2],
                                  start=g[0].ink, penult=g[-2].ink, end=g[-1].ink, next=sites[j].ink,
                                  box=','.join(map(str,bounds)))


def extract(reserve):
    ps={p['scan']:p for p in book() if p['scan'] not in PARTS|{129,130}
        and (p['scan'] in RESERVE)==reserve}
    for scan, rr in rows(ps.values()).items():
        p=ps[scan]
        for block in entries(rr):
            for r in block:
                pos='opening' if r is block[0] else 'final' if r is block[-1] else 'middle'
                gs=list(groups(p,r))
                for g in gs:
                    g.edge = r is rr[0] or r is rr[-1]
                    g.scan, g.row, g.pos, g.entry, g.folio=scan,r.n,pos,block[0].n,p['label']
                yield SimpleNamespace(scan=scan, row=r.n,pos=pos,groups=gs)


def compare(items, key, hit, left, right, predict=False):
    # Within each matching stratum compute a rate difference. When predicting
    # line positions, each ordered pair has the same weight including ties.
    strata=defaultdict(lambda: [Counter(),Counter()])
    for t in items:
        if t.pos in (left,right):
            strata[t.scan,key(t)][int(t.pos==right)][hit(t)] += 1
    totals=defaultdict(Counter)
    for (scan,_), (a,b) in strata.items():
        n,m=sum(a.values()),sum(b.values())
        if not n*m:
            continue
        w=n*m if predict else n*m/(n+m)
        wins=sum(a[x]*b[y] for x in a for y in b if x>y)
        losses=sum(a[x]*b[y] for x in a for y in b if x<y)
        totals[scan].update(dict(weight=w,delta=w*(wins-losses)/(n*m),n=n,m=m,
                                 hits1=n-a[0],hits2=m-b[0], wins=wins,losses=losses))
    pooled=Counter()
    for c in totals.values():
        pooled.update(c)
    if not pooled['weight']:
        return None
    d=pooled['delta']/pooled['weight']
    jk=[(pooled['delta']-c['delta'])/(pooled['weight']-c['weight'])
        for c in totals.values()] if len(totals)>1 else []
    k=len(jk)
    center=mean(jk) if k else 0
    se=sqrt((k-1)/k*sum((x-center)**2 for x in jk)) if k else None
    return pooled, d, se, [c['delta'] for c in totals.values()]


def main(reserve):
    prefix='reserve' if reserve else 'development'
    lines=list(extract(reserve))
    sites=[g for t in lines for g in t.groups]
    if reserve:
        dev=list(table(OUT/'development.tsv'))
        pairs=list(dict.fromkeys((int(t['penultimate']),int(t['last'])) for t in dev))
        directions={(int(t['penultimate']),int(t['last']),t['comparison'],t['match']):int(t['direction'])
                    for t in dev if t['unit']=='line'}
    else:
        pairs=[TARGET]+[p for p,n in Counter(g.pair for g in sites).most_common() if isinstance(p[1],int) and p!=TARGET][:3]
    assert len(pairs)==4
    stats=[]
    prevalence=[]
    for pair in pairs:
        u,v=pair
        def occurs(t):
            return any(g.pair==pair for g in t.groups)
        for pos in POSITIONS:
            sample=[t for t in lines if t.pos==pos]
            prevalence.append(dict(penultimate=u,last=v,position=pos,lines=len(sample),
                                   eligible=sum(bool(t.groups) for t in sample),positive=sum(map(occurs,sample)),
                                   sites=sum(len(t.groups) for t in sample),
                                   hits=sum(g.pair==pair for t in sample for g in t.groups)))
        tests=[
            ('line','scan',[t for t in lines if t.groups],lambda t:0),
            ('line','equal',[t for t in lines if t.groups],lambda t:len(t.groups)),
            ('line','count',[t for t in lines if t.groups],lambda t:len(t.groups)),
            ('group','scan',sites,lambda g:0),
            ('group','before',sites,lambda g:g.before),
            ('group','both',sites,lambda g:(g.before,g.after)),
            ('group','cups',sites,lambda g:(g.shaft,g.after)),
            ('group','whole',[g for g in sites if g.following],lambda g:(g.before,g.following)),
            ('group','same_last',[g for g in sites if g.pair[1]==v],lambda g:(g.before,g.after)),
            ('group','wide',[g for g in sites if 20<=g.gap<=150],lambda g:(g.before,g.after)),
            ('group','interior',[g for g in sites if not g.edge],lambda g:(g.before,g.after)),
        ]
        for left,right in combinations(POSITIONS,2):
            comp=left+'-'+right
            for unit,mode,sample,key in tests:
                line=unit=='line'
                hit=occurs if line else lambda g:g.pair==pair
                if mode=='count':
                    hit=lambda t:sum(g.pair==pair for g in t.groups)
                result=compare(sample,key,hit,left,right,line)
                if result is None:
                    continue
                totals,d,se,ds=result
                direction=''
                if line:
                    direction=directions[u,v,comp,mode] if reserve else (1 if d>=0 else -1)
                    score=50+direction*50*d
                else:
                    score=100*d
                radius=(50 if line else 100)*1.96*se if se is not None else None
                stats.append(dict(penultimate=u,last=v,comparison=comp,unit=unit,match=mode,
                                  first_n=totals['n'],second_n=totals['m'],first_hits=totals['hits1'],
                                  second_hits=totals['hits2'],scans=len(ds),positive=sum(x>1e-10 for x in ds),
                                  negative=sum(x< -1e-10 for x in ds),direction=direction,
                                  pairs=totals['weight'] if line else '',
                                  discordant=totals['wins']+totals['losses'] if line else '',
                                  score=round(score,3),lo=round(score-radius,3) if radius is not None else '',
                                  hi=round(score+radius,3) if radius is not None else ''))
    write(OUT/(prefix+'.tsv'),stats)
    write(OUT/(prefix+'-rates.tsv'),prevalence)
    if reserve:
        # Post-score check on concentration and repeated use of the same line.
        audit=[]
        for scan,rows_scan in groupby(lines,key=lambda t:t.scan):
            ll=list(rows_scan)
            for a in ll:
                if a.pos!='opening' or not a.groups:
                    continue
                for b in ll:
                    if b.pos!='final' or len(b.groups)!=len(a.groups):
                        continue
                    data=dict(scan=scan,opportunities=len(a.groups))
                    for t in (a,b):
                        data[t.pos]=t.row
                        data[t.pos+'_entry']=t.groups[0].entry
                        data[t.pos+'_hits']=sum(g.pair==TARGET for g in t.groups)
                        data[t.pos+'_start']=t.groups[0].start
                        data[t.pos+'_end']=t.groups[-1].end
                    audit.append(data)
        write(OUT/'pairs.tsv',audit)
        write(OUT/'examples.tsv',[dict(scan=g.scan,folio=g.folio,entry=g.entry,row=g.row,pos=g.pos,
            start=g.start,penult=g.penult,end=g.end,next=g.next,box=g.box,gap=g.gap,before=g.before,
            shaft=g.shaft[0],cups=g.shaft[1],after=g.after) for g in sites if g.pair==TARGET])


if __name__=='__main__':
    main('--reserve' in sys.argv)
