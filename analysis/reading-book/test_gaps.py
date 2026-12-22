"""Compare editorial gaps in held-out portions of the published reading book.

Run from the root with python3 analysis/reading-book/test_gaps.py
The TSV reports shares of sites that match a rule, never word probabilities.
The inventory and spacing judgments share editorial history across all folds.
"""
import csv
import json
import sys
from collections import Counter
from itertools import groupby
from pathlib import Path


BOOK = Path(__file__).with_name('readings.js')
BLOCKS = [(3, 42), (43, 82), (83, 120), (121, 158), (159, 182), (183, 206)]
GAPS = ('clear', 'possible', 'absent')


def samples(pages):
    """Keep adjacent positions in the same straight fragment, in book order."""
    for page in pages:
        for _, kind, runs in page['lines']:
            if kind != 'line':
                continue
            block, = [b for b in BLOCKS if b[0] <= page['scan'] <= b[1]]
            for _, fragment in groupby(runs, key=lambda run: run[1]):
                marks, gaps = [], []
                for _, _, before, _, _, items in fragment:
                    # Preserve the source. Pool openings with and without overhang.
                    marks.extend(items)
                    gaps.extend([before.removesuffix('^')] + ['absent'] * (len(items) - 1))
                for i in range(1, len(marks)):
                    assert gaps[i] in GAPS
                    for width in (1, 2):
                        if i < width or i + width > len(marks):
                            continue
                        window = marks[i-width:i+width]
                        # G13 is expanded. Internal cuts in a single ink location
                        # must never count as examples of unmarked word interiors.
                        if len({m[0] for m in window}) != len(window):
                            continue
                        if any(m[1] == '?' or m[4] for m in window):
                            continue
                        a, b = window[0], window[-1]
                        if width == 2:
                            # Hide both immediate neighbours, retaining only A,D
                            # from the four distinct locations A B | C D.
                            yield 'outer', block, gaps[i], a[1], b[1]
                        else:
                            yield 'adjacent', block, gaps[i], a[1], b[1]
                            yield 'variants', block, gaps[i], a[2] or a[1], b[2] or b[1]


def evaluate(counts, held):
    train = Counter()
    sizes = Counter()
    left, right, pairs = Counter(), Counter(), Counter()
    for (block, gap, a, b), n in counts.items():
        if block == held:
            continue
        # A second rule counts all adjacencies without consulting gap labels.
        left[a] += n
        right[b] += n
        pairs[a, b] += n
        if gap != 'possible':
            train[gap, a, b] += n
            sizes[gap] += n
    total = sum(left.values())
    results = Counter()
    for (block, gap, a, b), n in counts.items():
        if block != held:
            continue
        c, u = train['clear', a, b], train['absent', a, b]
        # Compare proportions within each class. Ties count as negative.
        match = c * sizes['absent'] > u * sizes['clear'] if c + u else None
        results['clear_enriched', gap, match] += n
        # Is this pair less common than independent draws of its two members?
        if left[a] and right[b]:
            depleted = pairs[a, b] * total < left[a] * right[b]
        else:
            depleted = None
        results['below_independence', gap, depleted] += n
    return results


def main():
    data = json.loads(BOOK.read_text().strip().removeprefix('const manuscript=').removesuffix(';'))
    modes = {name: Counter() for name in ('adjacent', 'variants', 'outer')}
    for mode, block, gap, a, b in samples(data['pages']):
        modes[mode][block, gap, a, b] += 1
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(['pair', 'rule', 'held_scans', 'gap', 'matches', 'scored', 'unseen', 'percent'])
    for mode, counts in modes.items():
        scores = {f'{a:03}-{b:03}': evaluate(counts, (a, b)) for a, b in BLOCKS}
        scores['all'] = sum(scores.values(), Counter())
        for rule in ('clear_enriched', 'below_independence'):
            if rule == 'below_independence' and mode != 'adjacent':
                continue
            for held, result in scores.items():
                for gap in GAPS:
                    yes, no, unseen = (result[rule, gap, k] for k in (True, False, None))
                    scored = yes + no
                    out.writerow([mode, rule, held, gap, yes, scored, unseen,
                                  f'{100 * yes / scored:.2f}' if scored else ''])


if __name__ == '__main__':
    main()
