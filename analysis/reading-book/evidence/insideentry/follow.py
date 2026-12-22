"""Exploratory exact witnesses and sensitivity to the final manuscript section."""
from collections import defaultdict
from statistics import mean
from test import HERE, model, collect, coords, points, Fit, pairs, vote


def key(v, tags):
    return tuple((s.codes, tuple(m[2] for m in s.ms) if tags else ()) for s in v)


def main():
    pages = model.book()
    info = {p['scan']:p for p in pages}
    data = {s:list(collect(rr)) for s,rr in model.rows(pages).items()
            if s not in model.PARTS | {129,130} and 3<=s<=206}
    witnesses, totals, sensitivity = [], [], []
    for fold in [1,2,3,4,5,6,0]:
        sample = 'development' if fold else 'reserve'
        train = [c for s,cs in data.items() if model.fold(s) not in (0,fold)
                 for c in cs if c.kind in ('end','wrap')]
        held = [c for s,cs in data.items() if model.fold(s)==fold for c in cs if c.kind=='wide']
        for tags in (False, True):
            hits = defaultdict(list)
            for c in train:
                for side, v in enumerate(c.sides()):
                    hits[side,key(v,tags)].append(c)
            strata = defaultdict(list)
            n, n_turn, n_both, expected, movable = 0, 0, 0, 0, 0
            for c in held:
                matches = [hits[i,key(v,tags)] for i,v in enumerate(c.sides())]
                left,right = [set(d.ink() for d in m if d.kind=='end') for m in matches]
                strata[c.scan,c.edges(),c.tags() if tags else None].append((bool(left),bool(right)))
                if not left or not right:
                    continue
                n += 1
                n_turn += int(bool(left & right))
                n_both += int(bool(set(d.ink() for d in matches[0] if d.kind=='wrap')
                                   & set(d.ink() for d in matches[1] if d.kind=='wrap')))
                if fold:
                    continue
                for i,m in enumerate(matches):
                    for d in m:
                        v = d.right if i else d.left[::-1]
                        witnesses.append(dict(target=c.ink(),variants=int(tags),
                                              half='opening' if i else 'closing',
                                              kind=d.kind,turn=d.ink(),scan=d.scan,folio=info[d.scan]['label'],
                                              row=d.row+i,window=points(v),box=coords(v),
                                              photo=str(HERE.parents[3]/info[d.scan]['source']),
                                              yale=info[d.scan]['yale']))
            for group in strata.values():
                a,b = map(sum,zip(*group))
                expected += a*b/len(group)
                if 0 < min(a,b) and max(a,b)<len(group):
                    movable += len(group)
            totals.append(dict(fold=fold,sample=sample,variants=int(tags),gaps=len(held),both=n,
                               expected=round(expected,6),movable=movable,
                               same_entry=n_turn,same_wrap=n_both))
        fit = Fit(c for c in train if c.scan<183)
        for s,cs in data.items():
            if model.fold(s) != fold:
                continue
            wide = [c for c in cs if c.kind=='wide']
            for c in wide:
                fit.score(c)
            results = [vote(a.closing,b.closing) for a,b in pairs(wide)]
            if results:
                sensitivity.append(dict(sample=sample,scan=s,pairs=len(results),
                                        fraction=round(mean(results),8)))
    model.write(HERE/'witnesses.tsv',witnesses)
    model.write(HERE/'complete.tsv',totals)
    model.write(HERE/'earlier-training.tsv',sensitivity)


if __name__ == '__main__':
    main()
