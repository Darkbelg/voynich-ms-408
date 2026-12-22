"""Descriptive bootstrap of the wrap minus stop difference in excess hit rates."""
import random
from check import model, OUT


def cluster(s):
    # Keep both faces and multi-leaf photographs together.
    label = next(t['folio'] for t in model.table(OUT.parent/'coverage.tsv') if int(t['scan'])==s)
    import re
    f = int(re.match(r'\d+',label)[0])
    for block in ({85,86},{88,89},{94,95},{100,101,102}):
        if f in block:
            return min(block)
    return f


def contrast(items):
    return 100*(sum(x[0] for x in items)/sum(x[1] for x in items)
                -sum(x[2] for x in items)/sum(x[3] for x in items))


def run(unit,tol):
    byscan = {}
    for t in model.table(OUT/'scans.tsv'):
        if (t['mode'],t['unit'],t['tolerance']) != ('tags',unit,tol) or not int(t['n']):
            continue
        byscan.setdefault(int(t['scan']),{})[t['kind']] = t
    totals = {}
    scans = 0
    for s,types in byscan.items():
        if not {'inside','wrap','stop'} <= set(types):
            continue
        scans += 1
        z = totals.setdefault(cluster(s),[0]*4)
        for i,k in ((0,'wrap'),(2,'stop')):
            z[i] += int(types[k]['near'])-float(types[k]['expected_near'])
            z[i+1] += int(types[k]['n'])
    items = list(totals.values())
    rng = random.Random(408)
    draws = sorted(contrast(rng.choices(items,k=len(items))) for _ in range(10000))
    return dict(unit=unit,tolerance=tol,scans=scans,clusters=len(items),
                difference_pp=round(contrast(items),4),low=round(draws[249],4),high=round(draws[9749],4))


if __name__ == '__main__':
    model.write(OUT/'contrast.tsv',[run(unit,tol) for unit in ('group','four') for tol in ('any','10')])
