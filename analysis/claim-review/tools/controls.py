"""Pick labelled control drawings by a fixed seed. A control needs a working name with fresh pictures in at least two other
families, so the true plant can be shown without its own book or that book's relatives. At most one control per name."""
import csv, random
from pool import pool, FAMILY, ROOT
BOOKS = 'auslasser marciana m873 belluno rome well336 florence pavia cotton sloane4016 carrara clm28531 well626'.split()
def choose(n=36, seed=20261221):
    r = random.Random(seed); P = pool(); cand = []
    for k, (name, fresh, used) in P.items():
        for f, v in fresh.items():
            for p in v:
                if p['book'] in BOOKS and len(set(fresh) - {f}) >= 2 and p['box' ] is not None: cand.append((k, name, f, p))
    names = sorted({c[0] for c in cand}); r.shuffle(names); out = []; per = {}
    for k in names:
        c = [x for x in cand if x[0] == k]; m = min(per.get(x[3]['book'], 0) for x in c)
        c = [x for x in c if per.get(x[3]['book'], 0) == m]; x = r.choice(c); per[x[3]['book']] = m + 1; out.append(x)
        if len(out) == n: break
    return out
if __name__ == '__main__':
    out = choose()
    with open(ROOT / 'analysis/claim-review/design/controls.tsv', 'w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow('control name_no true_name family picture book location label taxon image box'.split())
        for i, (k, name, fam, p) in enumerate(out, 1):
            w.writerow([f'C{i:02d}', k, name, fam, p['id'], p['book'], p['location'], p['label'], p['taxon'], p['image'], p['box']])
            print(f'C{i:02d}', k, name, '|', p['id'], '|', p['label'][:60], '|', p['taxon'][:40], '|', p['box'])
