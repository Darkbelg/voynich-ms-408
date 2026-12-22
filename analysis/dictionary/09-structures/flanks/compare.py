"""Reconcile raw facing edges and compare B's shape descriptions against local margins."""
import csv
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from random import Random

root = Path(__file__).resolve().parent

def read(who):
    with (root / who / 'intervals.tsv').open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    for i, d in enumerate(rows, 2):
        d['line'] = i
        for field in ('scan', 'row', 'width', 'y'):
            d[field] = int(d[field])
        for a,b in [('x_left','x0'),('x_right','x1')]:
            d[b] = int(d[a] if who == 'a' else d[b])
        assert d['x1'] - d['x0'] == d['width']
    return rows

A, B = read('a'), read('b')

def key(d):
    return d['scan'], d['row']

def match(t, ylimit):
    found, taken = {}, set()
    for a in A:
        for b in B:
            if key(a) != key(b):
                continue
            if max(abs(a[c]-b[c]) for c in ('x0','x1')) > t:
                continue
            if ylimit is not None and abs(a['y']-b['y']) > ylimit:
                continue
            # At the reported tolerances there are no competing partners.
            assert a['line'] not in found and b['line'] not in taken
            found[a['line']] = b
            taken.add(b['line'])
    return found

for t in (2,5,8,10,15):
    print('max edge error', t, 'counts for y limits 5 / 12 / none',
          *(len(match(t,y)) for y in (5,12,None)))

matched = match(8,12)
taken = {b['line'] for b in matched.values()}
def fields(d):
    return [d[c] for c in ('line','x0','x1','y','width')] if d else ['']*5

with (root/'alignment.tsv').open('w') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow('scan row status a_line a_x0 a_x1 a_y a_width b_line b_x0 b_x1 b_y b_width b_left b_right'.split())
    for k in sorted(set(map(key,A))):
        records = [(a,matched.get(a['line'])) for a in A if key(a)==k]
        records.extend((None,b) for b in B if key(b)==k and b['line'] not in taken)
        for a,b in sorted(records,key=lambda ab:(ab[0] or ab[1])['x0']):
            w.writerow([*k,'both' if a and b else 'A' if a else 'B',*fields(a),*fields(b),
                        b['left'] if b else '',b['right'] if b else ''])
print('A alone by width <25 / >=25',Counter(a['width']>=25 for a in A if a['line'] not in matched))
print('B alone before / beyond A fifth',Counter(b['x0']>max(a['x1'] for a in A if key(a)==key(b)) for b in B if b['line'] not in taken))

def counts(group):
    left, right = zip(*[(b['left'], b['right']) for b in group])
    pairs = list(combinations(range(len(group)),2))
    aligned = [(i,j) for i,j in pairs if left[i] == left[j]]
    expected = len(aligned)*sum(right[i]==right[j] for i,j in pairs)/len(pairs) if pairs else 0
    return list(right), aligned, expected, sum(left[i]=='tail' and right[i]=='triangle' for i in range(len(group))), left.count('tail')*right.count('triangle')/len(group)

def score(groups):
    return sum(sum(r[i]==r[j] for i,j in aligned) for r,aligned,*_ in groups)

def result(name, rows, grouping, trials=0):
    buckets = defaultdict(list)
    for b in rows:
        buckets[grouping(b)].append(b)
    groups = [counts(g) for g in buckets.values()]
    summary=[name,len(rows),score(groups),round(sum(g[2] for g in groups),3),
             sum(g[3] for g in groups),round(sum(g[4] for g in groups),3)]
    if trials:
        rng = Random(20261218)
        values = []
        for _ in range(trials):
            for r,*_ in groups:
                rng.shuffle(r)
            values.append(score(groups))
        values.sort()
        summary.extend([values[trials//40],values[trials*39//40]])
    else:
        summary.extend(['',''])
    return summary

page = lambda b:b['scan']
shared = list(matched.values())
with (root/'comparison.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('sample n repeated_pairs expected_pairs tail_triangle expected_tail_triangle q025 q975'.split())
    for s,rows,grouping in [
        ('both',shared,page),('both_by_row',shared,key),
        ('both_by_width',shared,lambda b:(page(b),b['width']>=40)),
        ('both_wide',[b for a,b in zip(A,[matched.get(r['line']) for r in A]) if b and min(a['width'],b['width'])>=35],page),
        ('both_excluding_2v_row2',[b for b in shared if key(b)!=(6,2)],page),
        ('both_strict',list(match(5,5).values()),page),
        ('both_relaxed',list(match(15,None).values()),page),
        ('all_B',B,page),('all_B_by_row',B,key)]:
        w.writerow(result(s,rows,grouping,10000))
    for n in sorted(set(map(page,B))):
        w.writerow(result(f'both_{n}',[b for b in shared if page(b)==n],page))
print('B shape counts on shared set')
print(Counter(b['left'] for b in shared),Counter(b['right'] for b in shared))
print(Counter((b['left'],b['right']) for b in shared))
