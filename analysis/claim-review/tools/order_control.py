"""Does shared entry order recover known relatives? Labelled herbals only. MS 408 is not read here.
Statistic: number of neighbour pairs (distance <= D in book A, both with a genus) whose two genera also occur
within D of each other in book B. Null: B's genus sets shuffled over B's positions. z and one-sided p."""
import random, sys, itertools
from collections import defaultdict
from genera import load
D = 1
def seqs():
    by = defaultdict(list)
    for p in load(): by[p['book']].append(frozenset(p['genera']))
    return {b: v for b, v in by.items() if sum(bool(s) for s in v) >= 40}
def pairs(seq, d=D):
    out = set()
    for i in range(len(seq)):
        for j in range(i + 1, min(len(seq), i + d + 1)):
            for g in seq[i]:
                for h in seq[j]:
                    if g != h: out.add(frozenset((g, h)))
    return out
def score(a, b): return len(pairs(a) & pairs(b))
def test(a, b, n=1000, seed=408):
    r = random.Random(seed); s = score(a, b); pa = pairs(a); null = []
    idx = [i for i, x in enumerate(b) if x]
    for _ in range(n):
        v = [b[i] for i in idx]; r.shuffle(v); c = list(b)
        for i, x in zip(idx, v): c[i] = x
        null.append(len(pa & pairs(c)))
    m = sum(null) / n; sd = (sum((x - m) ** 2 for x in null) / n) ** .5 or 1
    return s, m, (s - m) / sd, (1 + sum(x >= s for x in null)) / (n + 1)
if __name__ == '__main__':
    S = seqs()
    res = [(a, b, *test(S[a], S[b])) for a, b in itertools.combinations(S, 2)]
    for a, b, s, m, z, p in sorted(res, key=lambda r: -r[4]): print(f'{a:11}{b:11}{s:4} expected {m:5.2f}  z {z:6.1f}  p {p:.3f}')
