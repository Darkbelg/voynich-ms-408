"""Find leads for visual inspection after two slants. Print a TSV to standard output."""
import csv
from hashlib import sha256
from itertools import groupby
import json
from pathlib import Path
import sys

from PIL import Image

VIEW = Path(__file__).resolve().parents[1]
ROOT = VIEW.parents[1]
Image.MAX_IMAGE_PIXELS = None  # Known local foldouts, checked against the manifest.


def candidates(scan, guides):
    text = (VIEW / 'data' / f'{scan:03}.js').read_text()
    indexed = json.loads(text.removeprefix(f'receive({scan},').removesuffix(');\n'))
    for word, group in groupby(indexed, key=lambda r: r[1]):
        marks = list(group)
        for i, mark in enumerate(marks):
            ink, _, label, symbol, angle, *rest = mark
            if label == 'Group 13':
                parts = guides[str(ink)]
                if len(parts) != 4:
                    continue
                box = parts[-1]
                before = '✦'
            else:
                if i < 2 or symbol == '▼' or marks[i-2][3] != '▼' or marks[i-1][3] != '▼':
                    continue
                before = marks[i-3][3] if i > 2 else ''
                if before == '▼':
                    continue
                box = rest[:4]
            yield word, ink, label, before, int(i == len(marks)-1), angle, box


def pocket_score(data, w, h):
    """Grow four-connected light areas in the native green channel.

    When a region first connects to the edge, measure area times contrast.
    Ordinary paper texture, interfering strokes and solid blotches can all
    score highly. These are inspection priorities, never closure decisions.
    """
    parent = list(range(len(data)))
    order = sorted(parent, key=data.__getitem__, reverse=True)
    size = [1] * len(data)
    edge = [False] * len(data)

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    paper = data[order[len(order)//4]]
    best = 0
    for j in order:
        level = data[j]
        if paper - level > 160:
            break
        y, x = divmod(j, w)
        edge[j] = x in (0, w-1) or y in (0, h-1)
        neighbours = (j-1 if x else j, j+1 if x < w-1 else j,
                      j-w if y else j, j+w if y < h-1 else j)
        for a in neighbours:
            if data[a] < level or (data[a] == level and a >= j):
                continue
            a = root(a)
            if a == j:
                continue
            if edge[a] != edge[j]:
                area = size[j if edge[a] else a]
                if area > 0.033*w*h:
                    best = max(best, round(area*(paper-level)/(w*h), 3))
            size[j] += size[a]
            parent[a] = j
            edge[j] |= edge[a]
    return best


def main():
    guides = json.loads((VIEW / 'parts.js').read_text().removeprefix('const group13=').rstrip(';\n'))
    results = []
    with (ROOT / 'index.csv').open() as f:
        for record in csv.DictReader(f):
            scan = int(record['order'])
            targets = list(candidates(scan, guides))
            if not targets:
                continue
            path = ROOT / record['file']
            assert sha256(path.read_bytes()).hexdigest() == record['sha256']
            with Image.open(path) as im:
                assert im.mode == 'RGB'
                for word, ink, label, before, end, angle, box in targets:
                    l, t, r, b = box
                    pixels = im.crop(box).tobytes()[1::3]
                    score = pocket_score(pixels, r-l, b-t)
                    results.append((scan, word, ink, label, before, end, angle, *box, score))
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('scan run ink index_group before_slants at_end angle x0 y0 x1 y1 score'.split())
    writer.writerows(sorted(results, key=lambda r: -r[-1]))


if __name__ == '__main__':
    main()
