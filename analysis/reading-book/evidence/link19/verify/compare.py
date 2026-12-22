"""One-to-one checks against the separate link19 run."""
from pathlib import Path
from math import log2
from collections import Counter
import csv
import gzip

HERE = Path(__file__).resolve().parent


def read(path):
    with gzip.open(path, 'rt') as f:
        yield from csv.DictReader(f, delimiter='\t')


def key(r):
    return r['scan'], r['row'], r['ink']


def compare(path):
    independent = {}
    for r in read(path):
        assert key(r) not in independent
        independent[key(r)] = r
    n = len(independent)
    mismatch = Counter()
    max_error = 0.
    known = 0
    for t in read(path.parent.parent/path.name):
        r = independent.pop(key(t))
        for a,b in [('band','band'),('box','px'),('book','book'),('target','answer')]:
            if r[a] != t[b]:
                mismatch[a]+=1
        known += r['target']!='?'
        for i in '1234':
            if r['pick'+i] != t['guess'+i]:
                mismatch['pick'+i]+=1
                if mismatch['pick'+i]<3:
                    print('Different choice',key(t),i,r['pick'+i],t['guess'+i])
            if r['support'+i] != t['n'+i]:
                mismatch['support'+i]+=1
            if r['target']=='?':
                assert not t['log'+i]
                continue
            p = int(r['num'+i])/int(r['den'+i])
            err = abs(log2(max(1.e-6,p))-float(t['log'+i]))
            if err > 5.0001e-9:
                mismatch['log'+i]+=1
            max_error=max(max_error,err)
    assert not independent
    print(path.name,n,known,n-known,max_error,dict(mismatch),flush=True)
    return [path.name,n,known,n-known,max_error,sum(mismatch.values())]


if __name__ == '__main__':
    with (HERE/'agreement.tsv').open('w') as f:
        out = csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(['file','positions','known','unknown','max_abs_log2_error','mismatched_fields'])
        errors = 0
        for prefix in ('','neutral-'):
            for direction in ('forward','reverse'):
                row = compare(HERE/(prefix+direction+'.tsv.gz'))
                out.writerow(row)
                errors += row[-1]
        assert errors == 0, errors
