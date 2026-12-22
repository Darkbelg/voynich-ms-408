"""Edition 19 exploratory assay of complete and partial neighbours. No new ink calls."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import groupby, pairwise
from math import comb
from pathlib import Path
from ..model import book, rows, table, write, PARTS, HERE
from ..distances.find import full, gap, ROOT
from ..link19.base import eligible
from ..twosides19.base import box

OUT = HERE / 'pocketcontext20'
SHA = 'b2c801bb05639321e98ce0b0d21edce68993b82b2ccd566ff0a96055728b08a0'
CORE = ('G2','G296','G75')


def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest() == SHA:
        return book()
    from ..carry.previous import pages
    return pages('edition19')


def text(u):
    return ' '.join(map(str,u))


@dataclass
class Window:
    scan: int
    row: int
    left: tuple
    centre: tuple
    right: tuple
    sites: list
    d: list

    def inside(self):
        return self.d[len(self.left):len(self.left)+len(self.centre)+1]

    def wide(self):
        d = self.inside()
        return min(d[0],d[-1]) >= 20 and max(d[1:-1]) < 15

    def start(self):
        return self.sites[len(self.left)].ink

    def describe(self,ps,mode):
        p = ps[self.scan-1]
        i = len(self.left)
        j = i+len(self.centre)
        return dict(mode=mode,scan=self.scan,folio=p['label'],row=self.row,start=self.start(),
                    end=self.sites[j-1].ink,left=text(self.left),centre=text(self.centre),
                    right=text(self.right),box=box(self.sites[i:j]),flanked_box=box(self.sites),
                    inks=text(x.ink for x in self.sites),gaps=text('.' if x is None else x for x in self.d),
                    middle_gaps=text(self.inside()),wide=int(self.wide()),
                    left_grade=p['evidence'][self.sites[i-1].idx][1],
                    right_grade=p['evidence'][self.sites[j-1].idx][1],
                    local=str(ROOT/p['source']),yale=p['yale'])


def find(ps,rs,rule):
    for s,rr in rs.items():
        if s in PARTS|{129,130}:
            continue
        p = ps[s-1]
        for r in rr:
            if not eligible(r,p):
                continue
            for _,u in groupby(r.sites,key=lambda a:a.seg):
                u = list(u)
                d = [None]+[gap(a,b) for a,b in pairwise(u)]+[None]
                cuts = [0]+[i for i in range(1,len(u)) if (
                    p['evidence'][u[i-1].idx][0]=='space' if rule=='book' else d[i]>=rule)]+[len(u)]
                for l,i,j,h in zip(cuts,cuts[1:],cuts[2:],cuts[3:]):
                    if not 3 <= j-i <= 10:
                        continue
                    v = u[l:h]
                    if not all(a.codes for a in v) or not all(-25<=x<=150 for x in d[l:h+1] if x is not None):
                        continue
                    yield Window(s,r.n,tuple(map(full,u[l:i])),tuple(map(full,u[i:j])),
                                 tuple(map(full,u[j:h])),v,d[l:h+1])


def matches(t,k):
    a,b = t.left,t.right
    if k=='both':
        return a,b
    if k=='left':
        return a
    if k=='right':
        return b
    i,j = map(int,k.split('+'))
    if len(a)>=i and len(b)>=j:
        return a[-i:],b[:j]


def pmf(n,m,k):
    """Hits when k of n exchangeable sites draw m marked contexts without replacement."""
    return {i:comb(m,i)*comb(n-m,k-i)/comb(n,k) for i in range(max(0,k-n+m),min(m,k)+1)}


def test(ps,mode,z,examples,alternatives,tail=1,control='base'):
    short = [t for t in z if t.centre==CORE]
    pool = [t for t in z if len(t.centre)>3 and t.centre[-tail:]==CORE[-tail:]]
    long = [t for t in pool if t.centre[-3:]==CORE]
    for k in (('both','left','right','1+1','2+2','3+3','3+6') if control=='base' else ('right',)):
        lookup = defaultdict(list)
        for t in short:
            key = matches(t,k)
            if key is not None:
                lookup[key].append(t)
        def peers(t):
            return [x for x in lookup.get(matches(t,k),()) if (x.scan,x.row)!=(t.scan,t.row) and (control!='other_scan' or t.scan!=x.scan)]
        if k=='both' and tail==1:
            for t in z:
                if peers(t):
                    alternatives.append(dict(short=text(x.start() for x in peers(t)),**t.describe(ps,mode)))
        strata = defaultdict(Counter)
        pairs = set()
        for t in pool:
            is_long = t.centre[-3:]==CORE
            xs = peers(t)
            strata[t.scan,len(t.centre),t.right[0] if control=='first' else None][is_long,bool(xs)] += 1
            if is_long:
                for x in xs:
                    pairs.add((x.start(),t.start()))
                    if tail==1 and k in ('both','3+6'):
                        examples.append(dict(mode=mode,match=k,short=x.start(),long=t.start()))
        dist = {0:1.0}
        actual = mutable = 0
        for counts in strata.values():
            n = sum(counts.values())
            targets = counts[True,True]+counts[True,False]
            if not targets:
                continue
            actual += counts[True,True]
            hits = counts[True,True]+counts[False,True]
            if n>targets:
                mutable += targets
            step = pmf(n,hits,targets)
            out = defaultdict(float)
            for i,p in dist.items():
                for j,q in step.items():
                    out[i+j] += p*q
            dist = out
        assert abs(sum(dist.values())-1)<1e-8
        yield dict(mode=mode,match=k,tail=tail,control=control,short=len(short),long=len(long),pool=len(pool),
                   exchangeable=mutable,shortWithMatch=len({i for i,j in pairs}),pairs=len(pairs),
                   longWithMatch=actual,nullMean=round(sum(i*p for i,p in dist.items()),4),
                   tailGE=round(sum(p for i,p in dist.items() if i>=actual),5),
                   tailLE=round(sum(p for i,p in dist.items() if i<=actual),5))


def main():
    ps = edition()
    rs = rows(ps)
    sources = {int(t['scan']):t for t in table(HERE/'twosides19'/'sources.tsv')}
    scores,events,examples,alternatives = [],[],[],[]
    for rule in (20,15,10,'book'):
        all_windows = list(find(ps,rs,rule))
        for mode,z in [(str(rule),all_windows)]+([(str(rule)+'_wide',[t for t in all_windows if t.wide()])] if rule in (15,'book') else []):
            for tail in (1,2):
                for control in ('base','other_scan','first'):
                    scores.extend(test(ps,mode,z,examples,alternatives,tail,control))
        events.extend(t.describe(ps,str(rule)) for t in all_windows if t.centre[-3:]==CORE)
    for t in events+alternatives:
        src = sources[t['scan']]
        assert t['local']==src['local'] and Path(t['local']).is_file() and t['yale']==src['yale']
    for name,data in [('scores',scores),('events',events),('matches',examples),('alternatives',alternatives)]:
        write(OUT/(name+'.tsv'),data)


if __name__=='__main__':
    main()
