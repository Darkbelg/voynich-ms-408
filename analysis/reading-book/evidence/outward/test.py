"""Hide the second location of a close pair with both neighbours in sight."""
import hashlib
from collections import Counter, defaultdict
from functools import lru_cache
from math import log2
from random import Random
from pathlib import Path
import sys

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parents[1]))
from evidence.model import book, rows, fold, PARTS, write, BANDS

ROOT = DIR.parents[3]
SHA = 'cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'


def form(t):
    return '+'.join('G' + str(j) for j in t.codes)


def window(pages, limit):
    for scan, rr in rows(pages).items():
        if scan in PARTS | {129, 130}:
            continue
        p = pages[scan - 1]
        band = next(i for i, (l, r) in enumerate(BANDS, 1) if l <= scan <= r)
        for row in rr:
            if row.kind != 'line' or row.bad or row.n == 1 or row.n in p.get('detachedRows', []):
                continue
            for i in range(1, len(row.sites) - 4):
                z = row.sites[i:i+4]
                if row.sites[i-1].seg != row.sites[i+4].seg or not all(t.codes for t in z):
                    continue
                gaps = [b.box[0] - a.box[2] for a, b in zip(z, z[1:])]
                d = ''.join('C' if -25 <= g <= limit else 'W' if 20 <= g <= 150 else '?' for g in gaps)
                if d[1] != 'C' or '?' in d:
                    continue
                entry = dict(scan=scan, band=band, fold=fold(scan), folio=p['label'], row=row.n, spacing=d,
                             gaps=' '.join(map(str, gaps)), local=str(ROOT / p['source']), yale=p['yale'])
                for k, site in zip('LAYR', z):
                    entry[k] = form(site)
                    entry[k+'_ink'] = site.ink
                    entry[k+'_box'] = ' '.join(map(str, site.box))
                    entry[k+'_forms'] = '+'.join(m[2] or m[1] for m in site.ms)
                yield entry


class Model:
    def __init__(self, train):
        self.ct = ct = Counter()
        ys = Counter()
        for w in train:
            d, l, a, y, r = (w[k] for k in ('spacing','L','A','Y','R'))
            ys[y] += 1
            for k in [(d,a), (d,a,y), (d,a,y,l,r), (d,a,'L',l), (d,a,'R',r),
                      (d,a,y,'L',l), (d,a,y,'R',r)]:
                ct[k] += 1
        self.vocab = sorted(ys) + ['other']
        self.prior = {y:(ys[y]+1)/(sum(ys.values())+len(self.vocab)) for y in self.vocab}
        self.scores = lru_cache(maxsize=40000)(self.predict)

    def predict(self, d, l, a, r):
        ct = self.ct
        n = ct[d,a]
        pl = (ct[d,a,'L',l] + .1)/(n+20)
        pr = (ct[d,a,'R',r] + .1)/(n+20)
        base, tri, obs = {}, {}, {}
        for y in self.vocab:
            m = ct[d,a,y]
            base[y] = (m+5*self.prior[y])/(n+5)
            ll = (ct[d,a,y,'L',l]+5*pl)/(m+5)
            rr = (ct[d,a,y,'R',r]+5*pr)/(m+5)
            tri[y] = base[y]*ll*rr
            obs[y] = ct[d,a,y,l,r]
        norm = sum(tri.values())
        support = sum(obs.values())
        tri = {y:v/norm for y,v in tri.items()}
        full = {y:(obs[y]+10*tri[y])/(support+10) for y in tri}
        return base, tri, full, support

    def score(self, w, r):
        d, l, a, y = (w[k] for k in ('spacing','L','A','Y'))
        if y not in self.prior:
            y = 'other'
        b, t, f, n = self.scores(d, l, a, r)
        return log2(f[y]/t[y])

    def predict_window(self, w):
        d, l, a, y, r = (w[k] for k in ('spacing','L','A','Y','R'))
        ct = self.ct
        seen = ct['WCW',a,y] and any(ct[z,a,y] for z in ('CCW','WCC','CCC'))
        b, t, f, n = self.scores(d,l,a,r)
        w.update(shared=int(bool(seen)), train=n, matches=ct[d,a,y,l,r])
        if y not in self.prior:
            y = 'other'
        for name, prob in zip(('first','triple','full'),(b,t,f)):
            guess = max(prob, key=prob.get)
            w[name] = guess
            w[name+'_hit'] = int(guess == y and y != 'other')
            w[name+'_p'] = prob[y]
        w['triple_bits'] = log2(t[y]/b[y])
        w['gain'] = log2(f[y]/t[y])


def exchange(model, test, group):
    bucket = defaultdict(list)
    for w in test:
        bucket[w[group], w['spacing'], w['A'], w['Y']].append(w)
    for b in bucket.values():
        ls = set(w['L'] for w in b)
        rs = Counter(w['R'] for w in b)
        can = len(ls) > 1 and len(rs) > 1
        for w in b:
            w[group+'_varies'] = int(can)
            w[group+'_expected'] = (sum(n * model.score(w, r) for r, n in rs.items()) / len(b)
                                    if can else w['gain'])


def summarise(limit, sample, view, d, b):
    if not b:
        return
    by_scan = defaultdict(list)
    for w in b:
        by_scan[w['scan']].append(w)
    parts = [(sum(w['gain'] for w in v),sum(w['gain']-w['scan_expected'] for w in v), len(v))
             for v in by_scan.values()]
    rng = Random(408)
    boot = []
    difference = []
    for _ in range(2000):
        scores, delta, counts = zip(*rng.choices(parts, k=len(parts)))
        boot.append(sum(scores)/sum(counts))
        difference.append(sum(delta)/sum(counts))
    boot.sort()
    difference.sort()
    fields = ['first_hit','triple_hit','full_hit','triple_bits','gain','band_expected','scan_expected']
    return dict(limit=limit,sample=sample,view=view,spacing=d,windows=len(b),scans=len(parts),
                seen=sum(w['train']>0 for w in b),band_varies=sum(w['band_varies'] for w in b),
                scan_varies=sum(w['scan_varies'] for w in b),
                **{k:round(sum(w[k] for w in b)/len(b),6) for k in fields},
                low=round(boot[49],6),high=round(boot[1949],6),
                excess_low=round(difference[49],6),excess_high=round(difference[1949],6))


def followup(data, main_starts):
    # Descriptive comparisons after seeing the primary outcome.
    same = defaultdict(list)
    for w in data:
        if w['A'] == 'G64' and w['spacing'] in ('WCW','CCW'):
            same[w['scan'],w['L_forms'],w['R_forms']].append(w)
    matches = [w for b in same.values() if len({w['spacing'] for w in b})==2 for w in b]
    write(DIR/'matched.tsv', matches)
    write(DIR/'sites.tsv', [w for w in data if w['spacing']=='WCW'])
    counts = []
    balanced = []
    for sample in ['development','reserve']:
        part = [w for w in data if bool(w['fold']) == (sample == 'development')]
        for d in ['WCW','CCW','WCC','CCC']:
            c = Counter((w['A'],w['Y']) for w in part if w['spacing']==d)
            for (a,y),n in c.most_common():
                if a in main_starts:
                    counts.append(dict(sample=sample,spacing=d,A=a,Y=y,n=n))
        bins = defaultdict(list)
        for w in part:
            bins[w['scan'],w['A'],w['Y'],w['spacing']=='WCW'].append(w)
        for (s,a,y,isolated),z in bins.items():
            if not isolated:
                continue
            t = bins.get((s,a,y,False))
            if t:
                balanced.append(dict(sample=sample,scan=s,A=a,Y=y,wide=len(z),attached=len(t),
                    wide_gain=sum(w['gain'] for w in z)/len(z),
                    attached_gain=sum(w['gain'] for w in t)/len(t)))
    write(DIR/'balance.tsv',balanced)
    write(DIR/'counts.tsv',counts)


def main():
    source = DIR.parents[1] / 'readings.js'
    if hashlib.sha256(source.read_bytes()).hexdigest() == SHA:
        pages = book()
    else:
        from evidence.carry.previous import pages as archived
        pages = archived("edition10")
    result = []
    for limit in (6,12):
        data = list(window(pages,limit))
        assert len({w['Y_ink'] for w in data}) == len(data)
        starts = Counter(w['A'] for w in data if w['fold'] and w['spacing']=='WCW')
        main_starts = sorted({'G64'} | set(a for a,n in starts.most_common(6)))
        for fold_id in [1,2,3,4,5,6,0]:
            train = [w for w in data if w['fold'] and w['fold'] != fold_id]
            test = [w for w in data if w['fold'] == fold_id]
            model = Model(train)
            for w in test:
                model.predict_window(w)
            for group in ('band','scan'):
                exchange(model, test, group)
            model.scores.cache_clear()
        if limit==6:
            followup(data,main_starts)
        for sample in ['development','reserve']:
            part = [w for w in data if bool(w['fold']) == (sample == 'development')]
            for d in ['WCW','CCW','WCC','CCC','attached']:
                z = [w for w in part if (w['spacing']!='WCW' if d=='attached' else w['spacing']==d)]
                for v in ['all','shared'] + main_starts:
                    b = [w for w in z if v=='all' or (w['shared'] if v=='shared' else w['A']==v)]
                    record = summarise(limit,sample,v,d,b)
                    if record:
                        result.append(record)
                        if v in ['all','G64','shared']:
                            print(*record.values(),flush=True)
    write(DIR/'results.tsv',result)


if __name__ == '__main__':
    main()
