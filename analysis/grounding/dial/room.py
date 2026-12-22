"""Measure clockwise space and caption length for the nine closed rings of Yale 1006203.

Run with Python 3 (standard library). Add --crops to regenerate PNGs using Pillow.
Input coordinates are unscaled pixels.
"""
import ast
import csv
import hashlib
import sys
from collections import defaultdict
from math import atan2, degrees, dist, isclose, radians, sqrt
from pathlib import Path
from random import Random
from statistics import mean

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
SOURCE = HERE.parent / 'zodiac130'
DRAWS = 99_999
CROPS = {'gemini': (4200, 480, 5980, 1650),
         'crab': (6450, 895, 7630, 2030),
         'bull': (2220, 1460, 3740, 2400)}


def records(path, sep='\t'):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter=sep))


def data():
    source = next(r for r in records(PROJECT / 'index.csv', ',') if r['image_id'] == '1006203')
    assert hashlib.sha256((PROJECT / source['file']).read_bytes()).hexdigest() == source['sha256']
    if '--crops' in sys.argv:
        from PIL import Image
        with Image.open(PROJECT / source['file']) as image:
            for name, box in CROPS.items():
                image.crop(box).save(HERE / f'room-{name}.png')
    # Read the literal layout without loading unrelated transcription code.
    code = ast.parse((SOURCE / 'places.py').read_text())
    layout = next(ast.literal_eval(s.value) for s in code.body if isinstance(s, ast.Assign)
                  and s.targets[0].id == 'layout')
    centres = {p: (x, y) for p, x, y, *_ in layout}
    runs = {r['word']: r for r in records(SOURCE / 'runs.tsv') if r['role'] == 'label'}
    rings = defaultdict(list)
    for r in records(SOURCE / 'spaces.tsv'):
        if r['band'] != 'top':
            rings[int(r['panel']), r['band']].append(r)
    result = []
    for (p, band), rows in rings.items():
        cx, cy = centres[p]

        def angle(x, y):
            return degrees(atan2(x - cx, cy - y)) % 360

        heads = [(int(r['x']), int(r['y'])) for r in rows]
        radius = mean(dist(pt, (cx, cy)) for pt in heads)
        total = 0
        for i, row in enumerate(rows):
            assert int(row['head']) == i + 1
            start, end = heads[i], heads[(i + 1) % len(heads)]
            base = angle(*start)
            gap = (angle(*end) - base) % 360
            total += gap
            items = [runs[ref] for ref in row['refs'].split()]
            groups = ' '.join(r['groups'] for r in items)
            assert groups == row['groups']
            corners = []
            for item in items:
                x, y, u, v = map(int, item['box'].split())
                assert (angle((x+u)/2, (y+v)/2) - base) % 360 < gap
                corners.extend((angle(a, b) - base + 180) % 360 - 180
                               for a in (x, u) for b in (y, v))
            span = radius * radians(max(corners)-min(corners)) if items else None
            result.append(dict(panel=p, band=band, head=i+1, x=start[0], y=start[1],
                               next_x=end[0], next_y=end[1], degrees=gap,
                               relative=gap*len(heads)/360, chord_px=dist(start, end),
                               known=int(row['known']), runs=len(items),
                               count=len(groups.split()) if items else None, span_px=span,
                               segments=row['segments'], refs=row['refs'],
                               boxes=' | '.join(r['box'] for r in items)))
        assert isclose(total, 360)
    assert len(rings) == 9 and len(result) == 85 and sum(not r['runs'] for r in result) == 1
    return result


def paired(rows, x='relative', y='count', keep=lambda r: True):
    result = defaultdict(list)
    for r in rows:
        result[r['panel'], r['band']].append((r[x], r[y] if keep(r) else None))
    return list(result.values())


def reduce_ring(pairs):
    valid = [(x, y) for x, y in pairs if y is not None]
    if not valid:
        return 0, 0, 0
    mx, my = map(mean, zip(*valid))
    xx = xy = yy = 0
    for x, y in valid:
        xx += (x - mx)**2
        xy += (x - mx)*(y - my)
        yy += (y - my)**2
    return xx, xy, yy


def pooled(sums):
    xx, xy, yy = map(sum, zip(*sums))
    return xy/sqrt(xx*yy) if xx*yy else 0


def score(name, rings, rotate=False):
    n = sum(y is not None for ring in rings for _, y in ring)
    parts = [reduce_ring(ring) for ring in rings]
    corr = pooled(parts)
    slope = sum(xy for xx, xy, yy in parts) / sum(xx for xx, xy, yy in parts)
    print(f'{name:25} n={n:2d} r={corr: .4f} variance={corr**2:.4f} slope={slope: .3f}', end='')
    if rotate:
        rng = Random(1006203)
        cache = []
        for ring in rings:
            xs, ys = zip(*ring)
            cache.append([reduce_ring(zip(xs, ys[j:] + ys[:j])) for j in range(len(ring))])
        hits = sum(pooled([rng.choice(wheel) for wheel in cache]) >= corr - 1e-12
                   for _ in range(DRAWS))
        print(f'  rotations >= observed: {hits}/{DRAWS} p={(hits+1)/(DRAWS+1):.5f}', end='')
    print()


def prediction(rows):
    null = fitted = n = 0
    for row in rows:
        if row['count'] is None:
            continue
        train = [r for r in rows if r is not row and r['count'] is not None]
        xx, xy, yy = map(sum, zip(*(reduce_ring(ring) for ring in paired(train))))
        neighbours = [r for r in train if r['panel'] == row['panel'] and r['band'] == row['band']]
        base = mean(r['count'] for r in neighbours)
        pred = base + (xy/xx)*(row['relative'] - mean(r['relative'] for r in neighbours))
        null += (row['count'] - base)**2
        fitted += (row['count'] - pred)**2
        n += 1
        row.update(loo_mean=base, loo_fit=pred, error=row['count']-pred)
    print(f'Withheld RMSE: {sqrt(null/n):.4f} ring only, {sqrt(fitted/n):.4f} with space. '
          f'Reduction in squared error: {1-fitted/null:.4f}')


def main():
    rows = data()
    score('closed rings', paired(rows), True)
    prediction(rows)
    score('direct distance', paired(rows, x='chord_px'))
    score('blank as zero', paired([dict(r, count=r['count'] or 0) for r in rows]))
    score('known', paired(rows, keep=lambda r: r['known']))
    score('known and one run', paired(rows, keep=lambda r: r['known'] and r['runs'] == 1), True)
    score('box span', paired(rows, y='span_px'), True)
    for panel in range(1, 5):
        score(f'omit panel {panel}', paired([r for r in rows if r['panel'] != panel]))
    for p, band in dict.fromkeys((r['panel'], r['band']) for r in rows):
        score(f'{p} {band}', paired([r for r in rows if r['panel'] == p and r['band'] == band]))
    with (HERE / 'room.tsv').open('w') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 5) if isinstance(v, float) else v for k,v in row.items()})


if __name__ == '__main__':
    main()
