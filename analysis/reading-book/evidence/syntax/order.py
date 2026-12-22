"""Role and pairing tests on proposed entries from the MS 408 reading book."""
import csv
import json
from collections import defaultdict, Counter
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent / 'readings.js'
HOLD = {i for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                       (167,168),(175,176),(191,192),(199,200)] for i in range(a,b+1)}

@dataclass(eq=False)
class Row:
    scan: int
    folio: str
    n: int
    sites: list
    runs: list

    def __len__(self):
        return len(self.sites)

    def span(self):
        return self.sites[-1][-1][5][2] - self.sites[0][0][5][0]

    def window(self, mode):
        if mode=='edges':
            return self.sites[:3] + [None] + self.sites[-3:]
        if mode=='body':
            return self.sites[4:16]
        if mode=='later':
            return self.sites[16:28]
        raise ValueError(mode)

def entries(reserved):
    """Stop at a missing line, non-straight row, split row or uncertain opening/end."""
    pages = json.loads(DATA.read_text().removeprefix('const manuscript=').strip().rstrip(';'))['pages']
    for p in pages:
        scan = p['scan']
        if (scan in HOLD) != reserved or scan in (128,132,156,164,165,171,179,181):
            continue
        divisions = iter(p['divisions'])
        current = []
        prev = 0
        live = True
        for n,kind,runs in p['lines']:
            boundaries = [next(divisions) for _ in runs]
            if n!=prev+1 or kind!='line':
                live=False
            prev=n
            if kind!='line':
                continue
            if 'inside' in boundaries or n in p['layout']['open']:
                live=False
            if live:
                sites = [list(g) for _,g in groupby((s for r in runs for s in r[5]),lambda s:s[0])]
                assert len(sites)==len({s[0][0] for s in sites})
                current.append(Row(scan,p['label'],n,sites,runs))
            if boundaries[-1] in ('layout','star','reviewed','upper','lower'):
                if live:
                    yield current
                current=[]
                live=True

ROLES={'first_second':(0,1,3),'first_last':(0,-1,2),'second_last':(1,-1,3),'middle':(1,-2,4)}
def pairs(es,role,size=20):
    a,b,minimum=ROLES[role]
    return [(e[a],e[b]) for e in es if len(e)>=minimum and min(len(e[a]),len(e[b]))>=size]


POOL = {'G7':'G3','G6':'G4','G5':'G2'}
def tokens(row,mode,pool=False):
    for site in row.window(mode):
        if not site or any(s[4] or s[1]=='?' for s in site):
            yield None
        else:
            yield tuple(POOL.get(s[1],s[1]) if pool else s[1] for s in site)

def feature(row,mode,pool=False,order=False):
    seq=list(tokens(row,mode,pool))
    if not order:
        return Counter(s for s in seq if s)
    # Subtract exact expectation under a random reorder of the same bag.
    # Hold the missing positions fixed.
    pairs = Counter((x,y) for x,y in zip(seq,seq[1:]) if x and y)
    counts=Counter(x for x in seq if x)
    n=counts.total()
    if n>1:
        factor=pairs.total()/(n*(n-1))
        for x,m in counts.items():
            for y,k in counts.items():
                pairs[x,y] -= factor*m*(k-(x==y))
    return pairs

def diff(x,y):
    d=x.copy()
    d.subtract(y)
    return {k:v for k,v in d.items() if abs(v)>1e-10}

def dot(x,y):
    return sum(v*y.get(k,0) for k,v in x.items())

def predict(ps, q, mode,pool,order):
    """Signed regularized correlation of within-entry changes. Hold whole scans out."""
    changes={p:diff(*(feature(r,mode,pool,order) for r in p)) for p in ps+q}
    sums,denom=Counter(),Counter()
    page,denpage=defaultdict(Counter),defaultdict(Counter)
    for p in ps:
        scan=p[0].scan
        for k,v in changes[p].items():
            sums[k]+=v
            denom[k]+=v*v
            page[scan][k]+=v
            denpage[scan][k]+=v*v
    for p in q:
        scan=p[0].scan
        yield sum(v*(sums[k]-page[scan][k])/(16+denom[k]-denpage[scan][k]) for k,v in changes[p].items())

def neighbours(entries_,role,size):
    a,b,minimum=ROLES[role]
    for e,f in zip(entries_,entries_[1:]):
        if e[0].scan==f[0].scan and e[-1].n+1==f[0].n and min(len(e),len(f))>=minimum:
            quad=(e[a],e[b],f[a],f[b])
            if min(map(len,quad))>=size:
                yield quad

def cross(ps,q,mode):
    """Difference-of-differences. Marginal frequencies cancel for either slot."""
    sig={r:feature(r,mode) for p in ps+q for r in p}
    for t in (ps,q):
        for a,b,c,d in t:
            assert a.scan==b.scan==c.scan==d.scan
    diffs={p:(diff(sig[p[0]],sig[p[2]]),diff(sig[p[1]],sig[p[3]])) for p in ps+q}
    # Agreement of the two differences is simple matching. Learn whether changes
    # to one sign in the first slot predict another in the second.
    sums=Counter()
    page=defaultdict(Counter)
    for p in ps:
        x,y=diffs[p]
        for k,u in x.items():
            for l,v in y.items():
                sums[k,l]+=u*v
                page[p[0].scan][k,l]+=u*v
    for p in q:
        x,y=diffs[p]
        learnt=sum(u*v*(sums[k,l]-page[p[0].scan][k,l]) for k,u in x.items() for l,v in y.items())
        yield dot(x,y),learnt

def loc(row):
    return str(row.n)+'/'+str(row.sites[0][0][0])+'-'+str(row.sites[-1][0][0])

def write(name,rows):
    with (HERE/(name+'.tsv')).open('w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def evaluate(train, test, title):
    summary,order_rows,match_rows,locations=[],[],[],[]
    def report(task,role,mode,criterion,cases,scores):
        signs=[(s>1e-8)-(s< -1e-8) for s in scores]
        by=defaultdict(int)
        for p,s in zip(cases,signs,strict=True):
            by[p[0].scan]+=s
        if by:
            summary.append(dict(task=task,role=role,sample=mode,score=criterion,
                               n=len(signs),win=signs.count(1),tie=signs.count(0),loss=signs.count(-1),
                               pct=round(50+50*mean(signs),1),scans=len(by),scan_wins=sum(s>0 for s in by.values()),
                               scan_ties=sum(s==0 for s in by.values()),equal_scan_pct=round(50+50*mean(
                                   v/sum(p[0].scan==scan for p in cases) for scan,v in by.items()),1)))
    for role in ROLES:
        for mode,size in [('edges',20),('body',20),('later',32)]:
            p,q=pairs(train,role,size),pairs(test,role,size)
            scores={}
            for pool,order,criterion in [(False,False,'frequency'),(True,False,'pooled'),
                                         (False,True,'pair_order'),(True,True,'pooled_pair_order')]:
                scores[criterion]=list(predict(p,q,mode,pool,order))
            scores['width']=[x.span()-y.span() for x,y in q]
            scores['G7_G6']=[sum(z in (('G7',),('G6',)) for z in tokens(x,mode))-
                             sum(z in (('G7',),('G6',)) for z in tokens(y,mode)) for x,y in q]
            if mode=='body' and role=='first_second':
                controls=[(e[1],e[2]) for e in test if len(e)>=4 and min(map(len,e[:3]))>=20]
                report('shift_one',role,mode,'frequency',controls,list(predict(p,controls,mode,False,False)))
                for a,b in q:
                    for j,r in enumerate([a,b],1):
                        tags=defaultdict(list)
                        for site,t in zip(r.window(mode),tokens(r,mode)):
                            if t and len(t)==1 and t[0] in ('G3','G4','G6','G7','G2','G5'):
                                tags[t[0]].append(str(site[0][0]))
                        locations.append(dict(scan=r.scan,folio=r.folio,row=r.n,slot=j,
                                              left_ink=r.sites[4][0][0],right_ink=r.sites[15][0][0],
                                              **{k:' '.join(tags[k]) for k in ['G7','G3','G6','G4','G5','G2']}))
            for k,v in scores.items():
                report('order',role,mode,k,q,v)
                if mode=='body':
                    if role=='first_second':
                        ix=[i for i,(x,y) in enumerate(q) if x.n>1 and
                            len({r[1] for r in x.runs})==len({r[1] for r in y.runs})==1]
                        report('below_top_unsplit',role,mode,k,[q[i] for i in ix],[v[i] for i in ix])
                    ok=[i for i,(x,y) in enumerate(q) if min(x.span(),y.span())>=.8*max(x.span(),y.span())]
                    report('similar_width',role,mode,k,[q[i] for i in ok],[v[i] for i in ok])
            for i,(x,y) in enumerate(q):
                order_rows.append(dict(scan=x.scan,folio=x.folio,role=role,sample=mode,earlier=loc(x),later=loc(y),
                                       earlier_width=x.span(),later_width=y.span(),
                                       **{k:round(v[i],8) for k,v in scores.items()}))
            if mode=='later':
                continue
            p,q=list(neighbours(train,role,size)),list(neighbours(test,role,size))
            votes=list(cross(p,q,mode))
            for j,k in enumerate(['identity','learned']):
                report('pairing',role,mode,k,q,[v[j] for v in votes])
            for (a,b,c,d),(same,learned) in zip(q,votes):
                match_rows.append(dict(scan=a.scan,folio=a.folio,role=role,sample=mode,first_a=loc(a),
                                       second_a=loc(b),first_b=loc(c),second_b=loc(d),identity=same,learned=learned))
    print(title,len(test),'entries on',len({e[0].scan for e in test}),'scans')
    for label,rows in [('scores',summary),('locations',locations),('order',order_rows),('matches',match_rows)]:
        write(title+'-'+label,rows)

if __name__=='__main__':
    train=list(entries(False))
    if sys.argv[1:]==['--reserved']:
        evaluate(train,list(entries(True)),'reserved')
    elif not sys.argv[1:]:
        evaluate(train,train,'development')
    else:
        raise SystemExit('usage: order.py [--reserved]')
