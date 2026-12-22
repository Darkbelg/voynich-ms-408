"""Adjacency versus exchanging endings of groups with the same beginning."""
from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean
from itertools import groupby
from hashlib import sha256
from random import Random
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import model

BOOK = HERE.parents[1] / 'readings.js'
SEED = HERE.parent / 'insideentry' / 'parallel.tsv'
examples = list(model.table(SEED))
banned = {int(x) for r in examples for x in r['window'].split(',')}
source = {int(r['scan']) for r in examples}
assert len(examples) == 13 and len(banned) == 156


def code(v, tags=False):
    if tags:
        return tuple((s.codes, tuple(m[2] for m in s.ms)) for s in v)
    return tuple(s.codes for s in v)


def collect(row, runs, mode):
    if row.kind != 'line' or row.bad:
        return
    if mode == 'runs':
        groups = []
        start = 0
        for *_,ms in runs:
            n = len(set(m[0] for m in ms))
            groups.append(row.sites[start:start+n])
            start += n
        assert start == len(row.sites)
        for a,b in zip(groups,groups[1:]):
            if a[-1].seg == b[0].seg and len(a)>=4 and len(b)>=4:
                yield a,b
        return
    for _,g in groupby(row.sites,key=lambda x:x.seg):
        sites = list(g)
        gaps = [model.distance(a,b,'line') for a,b in zip(sites,sites[1:])]
        wide = [i+1 for i,d in enumerate(gaps) if 20<=d<=150]
        if mode == 'bounded':
            for i,j,k in zip(wide,wide[1:],wide[2:]):
                if min(j-i,k-j)>=4 and min(gaps[i:k-1])>=-25 and max(gaps[i:k-1])<=150:
                    yield sites[i:j],sites[j:k]
        else:
            for j in range(6,len(sites)-5):
                if mode=='all6' or j in wide:
                    yield sites[j-6:j],sites[j:j+6]


class Pair:
    def __init__(self,row,l,r,tags):
        self.row = row.n
        self.left = code(l,tags)
        self.right = code(r,tags)
        self.a = self.left[-3:]
        self.b = self.right[-3:]
        self.sites = l+r
        self.cut = l[-1].ink
        self.ids = frozenset(a.ink for a in self.sites)
        assert len(self.ids)==len(self.sites)
        self.gap = model.distance(l[-1],r[0],'line')

    def group(self,kind):
        extra = {'length':len(self.left), 'last1':self.b[-1:], 'last2':self.b[-2:],
                 'inset':(self.left[-2:],len(self.left)), 'bothheads':self.left[:-3],
                 'margins':self.margin}.get(kind)
        return self.a[-1],self.right[:-3],extra

    def export(self,scan,p,kind,controls):
        v = self.sites
        box = ' '.join(str(f(a.box[i] for a in v)) for i, f in enumerate([min,min,max,max]))
        photo = HERE.parents[3]/p['source']
        assert photo.is_file()
        return dict(test=kind,scan=scan,folio=p['label'],row=self.row,cut=self.cut,gap=self.gap,
                    left=len(self.left),right=len(self.right),box=box,
                    sites=','.join(str(a.ink) for a in v),
                    controls=','.join(str(c.cut) for c in controls),
                    book=f"{BOOK.parent}/index.html#{scan}/{self.cut}/{v[len(self.left)-1].part}",
                    photo=str(photo),yale=p['yale'])


def evaluate(items,scan,p,kind,suffix,examples_out):
    strata = defaultdict(list)
    for it in items:
        if kind=='distinct' and min(len(set(it.a)),len(set(it.b)))<3: continue
        if kind=='without3' and suffix in (it.a,it.b): continue
        if kind=='without2' and suffix[1:] in (it.a[1:],it.b[1:]): continue
        if kind=='last2' and it.a[1:]!=it.b[1:]: continue
        if kind=='last1' and it.a[2:]!=it.b[2:]: continue
        strata[it.group(kind)].append(it)
    n=hits=informative=wins=losses=0
    expected=modal=0.
    for group in strata.values():
        for it in group:
            alt = [c for c in group if c.ids.isdisjoint(it.ids)
                   and (kind!='near' or abs(it.row-c.row)<=5)]
            if not alt: continue
            counts = Counter(c.b for c in alt)
            top = max(counts.values())
            n += 1
            hit = int(it.a==it.b)
            chance = counts[it.a]/len(alt)
            mode = int(counts[it.b]==top)/sum(x==top for x in counts.values())
            expected += chance
            hits += hit
            modal += mode
            informative += hit!=chance
            wins += hit>mode
            losses += hit<mode
            if kind in ('runs','last2'):
                examples_out.append(dict(**it.export(scan,p,kind,alt),copy=hit,
                    exchanged=round(chance,8),mode=round(mode,8),modes=sum(x==top for x in counts.values()),
                    best_votes=top,copy_votes=counts[it.a],true_votes=counts[it.b]))
    if n:
        return dict(test=kind,scan=scan,reserve=int(scan in model.RESERVE),seed=int(scan in source),
                    n=n,hits=hits,expected=expected,mode=modal,
                    diff=(hits-expected)/n,copy_adv=(hits-modal)/n,informative=informative,
                    wins=wins,losses=losses)


def summaries(results):
    rng = Random(30561)
    for kind,group in groupby(sorted(results,key=lambda r:r['test']),key=lambda r:r['test']):
        rows = list(group)
        for include in (True,False):
            for reserve in (False,True):
                part = [r for r in rows if r['reserve']==reserve and (include or not r['seed'])]
                if not part: continue
                def rate(key): return round(mean(r[key]/r['n'] for r in part),7)
                def total(key): return round(sum(r[key] for r in part),7)
                deltas = [r['diff'] for r in part]
                k = len(part)
                draws = sorted(sum(rng.choices(deltas,k=k))/k for _ in range(4000))
                yield dict(test=kind,sample='reserve' if reserve else 'development',
                    omit_seed_scans=int(not include),scans=k,n=total('n'),hits=total('hits'),
                    expected=total('expected'),mode=total('mode'),actual_rate=rate('hits'),
                    swap_rate=rate('expected'),mode_rate=rate('mode'),lift=round(mean(deltas),7),
                    lo=round(draws[100],7),hi=round(draws[3899],7),
                    pos=sum(x>1e-10 for x in deltas),neg=sum(x< -1e-10 for x in deltas),
                    informative=total('informative'),wins=total('wins'),losses=total('losses'))


def main():
    assert sha256(BOOK.read_bytes()).hexdigest()=='cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'
    pages = model.book()
    rows = model.rows(pages)
    byink = {a.ink:a for s in source for row in rows[s] for a in row.sites}
    seed = {code([byink[int(x)] for x in ex['window'].split(',')]) for ex in examples}
    assert len(seed)==1
    v, = seed
    assert v[3:6]==v[9:] and v[2]!=v[8]
    results, details = [], []
    for s,rr in rows.items():
        if s in model.PARTS | {129,130} or not 3<=s<=206: continue
        p = pages[s-1]
        assert p['scan']==s
        for mode in ('runs','bounded','all6','wide6'):
            items, tagged = [],[]
            for row,(_,_,runs) in zip(rr,p['lines']):
                for l,r in collect(row,runs,mode):
                    if l[-4].codes==r[-4].codes or any(a.ink in banned or not a.codes for a in l+r):
                        continue
                    for tags in ([False,True] if mode=='runs' else [False]):
                        it = Pair(row,l,r,tags)
                        it.margin = (l[0] is row.sites[0],r[-1] is row.sites[-1])
                        (tagged if tags else items).append(it)
            kinds = [mode]
            if mode=='runs':
                kinds += ['near','last1','last2','tags','distinct','without3','without2','length',
                          'margins','inset','bothheads']
            for kind in kinds:
                out = evaluate(tagged if kind=='tags' else items,s,p,kind,v[9:],details)
                if out: results.append(out)
    model.write(HERE/'sites.tsv',details)
    model.write(HERE/'scans.tsv',results)
    model.write(HERE/'totals.tsv',list(summaries(results)))


if __name__=='__main__':
    main()
