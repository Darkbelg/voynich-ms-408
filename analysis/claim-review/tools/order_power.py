"""How many wrong names can the order test survive? Labelled herbals only.
Take 134 consecutive entries of a book with a known relative, keep names on 60 of them, replace a share of those names
with random genera from the pool of all books, optionally break every second neighbour link (as if leaves were rebound at random),
then run the order test against the known relative. Detection = one-sided p <= .01 (shuffling the relative)."""
import random, sys
from order_control import seqs, pairs
def run(a, b, err, rebind, reps=60, n=200, seed=1):
    r = random.Random(f'{seed}{err}{rebind}'); pool = [g for v in ALL.values() for s in v for g in s]; hit = 0
    pb_idx = [i for i, x in enumerate(b) if x]
    for _ in range(reps):
        k = r.randrange(0, max(1, len(a) - 134 + 1)); w = list(a[k:k + 134])
        named = [i for i, x in enumerate(w) if x]; keep = set(r.sample(named, min(60, len(named))))
        w = [x if i in keep else frozenset() for i, x in enumerate(w)]
        for i in keep:
            if r.random() < err: w[i] = frozenset([r.choice(pool)])
        if rebind:
            leaves = [w[i:i + 2] for i in range(0, len(w), 2)]; r.shuffle(leaves); w = [x for l in leaves for x in l]
        pa = pairs(w); s = len(pa & pairs(b)); ge = 0
        for _ in range(n):
            v = [b[i] for i in pb_idx]; r.shuffle(v); c = list(b)
            for i, x in zip(pb_idx, v): c[i] = x
            ge += len(pa & pairs(c)) >= s
        hit += (1 + ge) / (n + 1) <= .01
    return hit / reps
if __name__ == '__main__':
    ALL = seqs()
    print('pair                 leaves   ' + ''.join(f'{e:>7.0%}' for e in (0, .25, .5, .7, .85)) + '   share of names wrong')
    for x, y in (('m873', 'well626'), ('nap', 'm652'), ('jac', 'nap'), ('florence', 'pavia')):
        for rb in (False, True):
            print(f"{x:9}{y:11} {'shuffled' if rb else 'in order'} " + ''.join(f'{run(ALL[x], ALL[y], e, rb):7.0%}' for e in (0, .25, .5, .7, .85)), flush=True)
