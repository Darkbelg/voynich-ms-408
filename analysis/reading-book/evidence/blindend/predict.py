"""Numerical comparisons only, using the twelfth reading book. Python 3.10+."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations, pairwise
from math import log2
from pathlib import Path
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import model
sys.path.insert(0,str(HERE.parents[1]))
from evidence.hidden.predict import edition

def addr(word):
    if not word:
        return ''
    sites = word.sites
    box = [fn(a.box[i] for a in sites) for i, fn in enumerate([min,min,max,max])]
    return f"{sites[0].ink}-{sites[-1].ink} " + ' '.join(map(str,box))

@dataclass
class Word:
    sites: list
    key: tuple
    # left and right must be a row edge or proposed division within a fragment
    firm: bool

def words(row, evidence, mode):
    start, valid_left = 0, True
    for i, a in enumerate(row.sites):
        edge = i+1 == len(row.sites)
        split = not edge and a.seg != row.sites[i+1].seg
        cut = (a.reason in ('possible','clear') if mode=='recorded'
               else evidence[a.idx][0]=='space')
        if not (edge or split or cut):
            continue
        chunk = row.sites[start:i+1]
        ok = valid_left and not split and all(p.codes for p in chunk)
        if mode=='noOpen':
            ok &= all(evidence[p.idx][1] != 'open' for p in chunk[:-1])
        key = tuple(tuple((m[1],m[2]) for m in p.ms) if mode=='tags' else p.codes
                    for p in chunk)
        yield Word(chunk,key,ok)
        start, valid_left = i+1, not split

@dataclass
class Target:
    scan: int
    start: int
    n: int
    stop: bool
    row: object
    word: Word
    earlier: list
    first: object

def prepare(pages, rs, mode):
    counts, targets = defaultdict(Counter), defaultdict(list)
    for scan, rr in rs.items():
        if scan in model.PARTS | {129,130}:
            continue
        ev = pages[scan-1]['evidence']
        start = None
        for row in rr:
            if row.kind!='line' or row.bad:
                start = None
                continue
            ws = list(words(row,ev,mode))
            counts[model.fold(scan)].update(w.key for w in ws if w.firm)
            if row.n==1 or (start is not None and row.n==start):
                start, earlier, first = row.n, [], ws[0] if ws[0].firm else None
            if not model.trans(row):
                start = None
                continue
            stop = ev[row.sites[-1].idx][0]=='stop'
            assert stop == row.end
            if start is not None:
                earlier.extend(w for w in ws[:-1] if w.firm)
                w = ws[-1]
                if w.firm and len(ws)>1 and len(w.key)>=3 and earlier:
                    assert w.sites[0] is not row.sites[0]
                    assert first is None or earlier[0] is first
                    targets[scan].append(Target(scan,start,row.n,stop,row,w,earlier.copy(),first))
                if w.firm:
                    earlier.append(w)
            if stop:
                start = row.n+1
    return counts,targets

def fit(counts, f):
    train = sum((counts[k] for k in range(1,7) if k!=f),Counter())
    df = Counter()
    for key,count in train.items():
        for pair in set(pairwise(key)):
            df[pair] += count
    base = log2(1+train.total())
    return train, {p:base-log2(1+n) for p,n in df.items()}, base

def evaluate(t, candidate, fit, opening=False):
    if opening and not t.first:
        return None,None
    earlier = [t.first] if opening else t.earlier
    whole = next((w for w in earlier if w.key==candidate.key),None)
    pairs = {p for w in earlier for p in pairwise(w.key)}
    _, weight, unseen = fit
    return whole, sum(weight.get(p,unseen) for p in pairwise(candidate.key) if p in pairs)/(len(candidate.key)-1)

def compare(a,b,kind,fit):
    assert a.scan==b.scan
    if kind=='paired':
        assert a.stop and not b.stop and a.start==b.start and a.n==b.n+1
        trials = [(b,a.word,b.word)]
    else:
        assert a.stop==b.stop and a.start!=b.start
        trials = [(a,a.word,b.word),(b,b.word,a.word)]
    result = {}
    for opening in [False,True]:
        if opening and not all(t.first for t,_,_ in trials):
            continue
        x,y = 'first_exact' if opening else 'exact','first_pairs' if opening else 'pairs'
        result[x] = result[y] = 0
        for t,true,false in trials:
            good,g = evaluate(t,true,fit,opening)
            bad,h = evaluate(t,false,fit,opening)
            result[x] += bool(good)-bool(bad)
            result[y] += g-h
        result[y] = round(result[y],10)
    if kind=='paired':
        result['frequency'] = fit[0][a.word.key]-fit[0][b.word.key]
    return result

def filters(a,b):
    x,y = a.word.key,b.word.key
    def similar(u,v):
        return (abs(len(u.sites)-len(v.sites))<=5 and
                abs(u.sites[-1].box[2]-v.sites[-1].box[2])<=100 and
                abs((u.sites[-1].box[2]-u.sites[0].box[0])-
                    (v.sites[-1].box[2]-v.sites[0].box[0]))<=100)
    yield 'all'
    if min(len(x),len(y))>=4: yield '4plus'
    if len(x)==len(y): yield 'length'
    if x[-1]==y[-1]: yield 'last'
    if similar(a.row,b.row): yield 'extent'
    if a.start>1 and b.start>1: yield 'known'

def run():
    pages = edition()
    rs = model.rows(pages)
    totals, sites, paired, scans = [],[],[],[]
    for mode in ['trial','recorded','tags','noOpen']:
        counts, targets = prepare(pages,rs,mode)
        fits = {f:fit(counts,f) for f in range(7)}
        results = defaultdict(lambda:defaultdict(Counter))
        for s, tt in sorted(targets.items()):
            f = model.fold(s)
            sample = 'dev' if f else 'reserve'
            for a in tt:
                hit,score = evaluate(a,a.word,fits[f])
                op,opening = evaluate(a,a.word,fits[f],True)
                sites.append(dict(mode=mode,sample=sample,band=f,scan=s,folio=pages[s-1]['label'],
                                start=a.start,row=a.n,role='stop' if a.stop else 'wrap',
                                target=addr(a.word),length=len(a.word.key),choices=len(a.earlier),
                                echo=addr(hit),first=addr(a.first),first_hit=int(bool(op)) if a.first else '',
                                overlap=round(score,6),first_overlap=round(opening,6) if a.first else ''))
            for b,a in combinations(tt,2):
                if a.start==b.start:
                    if not a.stop or a.n!=b.n+1:
                        continue
                    kind='paired'
                elif a.stop==b.stop:
                    kind='stops' if a.stop else 'wraps'
                else:
                    continue
                contrast=compare(a,b,kind,fits[f])
                controls=list(filters(a,b))
                if mode=='trial' and kind=='paired':
                    paired.append(dict(sample=sample,band=f,scan=s,start=a.start,stop=a.n,wrap=b.n,
                                        target=addr(a.word),alternative=addr(b.word),choices=len(b.earlier),
                                        stop_echo=addr(evaluate(b,a.word,fits[f])[0]),
                                        wrap_echo=addr(evaluate(b,b.word,fits[f])[0]),
                                        controls=' '.join(controls),
                                        **{k:contrast.get(k,'') for k in ['exact','pairs','first_exact','first_pairs','frequency']}))
                for control in controls:
                    for metric,v in contrast.items():
                        results[sample,kind,control,metric][s][(v>0)-(v<0)] += 1
        for (sample,kind,control,metric),by in results.items():
            c=sum(by.values(),Counter())
            scores = {s:(t[1]+.5*t[0])/t.total() for s,t in by.items()}
            row=dict(mode=mode,sample=sample,kind=kind,control=control,metric=metric)
            totals.append(dict(**row,scans=len(by),n=c.total(),wins=c[1],ties=c[0],losses=c[-1],
                               above=sum(p>.5 for p in scores.values()),below=sum(p<.5 for p in scores.values()),
                               pct=round(100*mean(scores.values()),3)))
            if mode=='trial':
                for s,t in by.items():
                    scans.append(dict(**row,scan=s,band=model.fold(s),wins=t[1],ties=t[0],losses=t[-1],pct=round(100*scores[s],3)))
    for label,data in [('sites',sites),('paired',paired),('totals',totals),('scans',scans)]:
        model.write(HERE/f'{label}.tsv',data)

if __name__=='__main__':
    run()
