"""Build offline box comparisons. Run python3 retrieval/build.py in 09-structures."""
from collections import defaultdict
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageFilter

HERE = Path(__file__).resolve().parent
ATLAS = HERE.parents[1] / '08-concordance'
CENTRES = np.arange(-8, 15, 0.5, dtype=np.float32)


def crops(page, boxes):
    """Use one open source at a time. A uv crop already includes its local turn."""
    views = {z['id']: z['view'] for z in page['regions']}
    jobs = defaultdict(list)
    for i, box in enumerate(boxes):
        if box.get('uv'):
            jobs[views[box['zone']]].append((i, box['uv'], 0))
        else:
            jobs[page['file']].append((i, box['b'], box.get('turn') or 0))
    for source, items in jobs.items():
        with Image.open(ATLAS / source) as image:
            for i, rect, turn in items:
                x, y, a, d = rect
                if not (0 <= x < a <= image.width and 0 <= y < d <= image.height):
                    raise ValueError((source, boxes[i]['id'], rect, image.size))
                patch = image.crop(rect).convert('L')
                yield i, patch.rotate(-turn, expand=True) if turn else patch


def span(mass):
    # Bound central 98% of contrast on each axis. Trim padding for comparison only.
    sums = mass.cumsum()
    start, stop = sums.searchsorted(sums[-1] * np.array([.01, .99]))
    return max(0, int(start) - 1), min(len(sums), int(stop) + 2)


def unit(x):
    v = x.ravel().astype(np.float32)
    return v / max(1e-8, float(np.linalg.norm(v)))


def size_profile(ratio):
    return unit(np.exp(-((CENTRES - np.log2(ratio)) / .65) ** 2))


def describe(patch):
    dark = ImageChops.subtract(patch.filter(ImageFilter.BoxBlur(12)),
                               patch.filter(ImageFilter.BoxBlur(1)), offset=-8)
    ink = np.asarray(dark)
    if not ink.any():
        return None
    x, a = span(ink.sum(axis=0))
    y, d = span(ink.sum(axis=1))
    field = dark.crop((x, y, a, d))
    density = np.asarray(field.resize((24, 12), Image.Resampling.BILINEAR))
    # Pool unsigned horizontal, vertical and diagonal edge components locally.
    small = np.asarray(field.resize((48, 24), Image.Resampling.BILINEAR), dtype=np.float32)
    dy, dx = np.gradient(small)
    diagonal = np.minimum(abs(dx), abs(dy))
    edges = np.stack((abs(dx) - diagonal, abs(dy) - diagonal,
                      diagonal * (dx * dy >= 0), diagonal * (dx * dy < 0)))
    pooled = edges.reshape(4, 6, 4, 12, 4).sum(axis=(2, 4))
    return unit(np.concatenate((.60**.5 * unit(density), .25**.5 * unit(pooled),
                                .10**.5 * size_profile(field.width / field.height),
                                .05**.5 * size_profile(field.width))))


def rank(features, scans):
    """Blockwise cosine comparison, then choose a single best example per scan."""
    starts = np.flatnonzero(np.r_[True, scans[1:] != scans[:-1]])
    ends = np.r_[starts[1:], len(scans)]
    for left in range(0, len(features), 256):
        block = features[left:left+256]
        # Accelerate can raise spurious floating-point flags. Check actual results.
        with np.errstate(all='ignore'):
            scores = block @ features.T
        if not np.isfinite(scores).all():
            raise ValueError('nonfinite similarity')
        scores *= 10000
        scores = np.rint(scores, out=scores).clip(0, 10000, out=scores).astype(np.int16)
        best = np.maximum.reduceat(scores, starts, axis=1)
        best[scans[left:left+len(block), None] == scans[starts]] = 0
        for row, peaks in zip(scores, best):
            hits = []
            for j in np.argsort(-peaks, kind='stable')[:10]:
                if not peaks[j]:
                    break
                index = starts[j] + row[starts[j]:ends[j]].argmax()
                hits.append(int(index) * 10001 + int(peaks[j]))
            yield hits


def build(maps, output):
    pages = json.loads((ATLAS / 'atlas.js').read_text().split('=', 1)[1].rstrip(';\n'))
    keys, vectors, offsets = [], [], {}
    for scan in sorted(maps, key=int):
        n = int(scan)
        boxes = maps[scan]
        if not boxes:
            continue
        if len(set(b['id'] for b in boxes)) != len(boxes):
            raise ValueError(f'duplicate ID on scan {n}')
        offsets[n] = len(keys)
        keys.extend((n, b['id']) for b in boxes)
        group = [None] * len(boxes)
        for i, patch in crops(pages[n-1], boxes):
            group[i] = describe(patch)
        vectors.extend(group)
    flat = [key for key, v in zip(keys, vectors) if v is None]
    print(f'{len(keys)} boxes, {len(flat)} without contrast', flat, flush=True)
    blank = np.zeros_like(next((v for v in vectors if v is not None), np.zeros(1, dtype=np.float32)))
    features = np.stack([blank if v is None else v for v in vectors])
    scans = np.array([n for n, _ in keys])
    with output.open('w') as f:
        f.write('var near = (() => {\nconst keys = ')
        json.dump(keys, f, separators=(',', ':'))
        f.write(';\nconst offsets = ')
        json.dump(offsets, f)
        f.write(';\nconst rows = [\n')
        for hits in rank(features, scans):
            f.write(json.dumps(hits, separators=(',', ':')) + ',\n')
        f.write("""];
return function near(n, id) {
    n = Number(n);
    for (let i = offsets[n]; i < keys.length && keys[i][0] === n; i++) {
        if (keys[i][1] === id)
            return rows[i].map(v => [...keys[Math.floor(v / 10001)], (v % 10001) / 10000]);
    }
    return [];
};
})();
""")


if __name__ == '__main__':
    build(json.loads((HERE.parent / 'maps.json').read_text()), HERE / 'data.js')
