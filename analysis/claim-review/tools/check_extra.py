"""python3 check_extra.py FILE.tsv ID ..."""
import csv, sys
V = {'class': 'complete shortened root leaf flower stem prepared object vessel', 'sure': 'yes no', 'cutface': 'y n', 'binding': 'y n', 'neighbour': 'none touches joined', 'edge': 'whole cut fold hidden'}; C = ['id'] + list(V) + ['breaks', 'deciding']
if __name__ == '__main__':
    R = list(csv.DictReader(open(sys.argv[1]), delimiter='\t', quoting=csv.QUOTE_NONE)); e = [] if R and list(R[0]) == C else ['header must be: ' + ' '.join(C)]
    if not e:
        e = [f"{r['id']}: {k}={r[k]!r} not in {v}" for r in R for k, v in V.items() if r[k] not in v.split()]; h = [r['id'] for r in R]; e += [f'missing {w}' for w in sys.argv[2:] if w not in h] + [f'twice {x}' for x in set(h) if h.count(x) > 1]
    print('\n'.join(e[:30]) if e else f'OK {len(R)} rows'); sys.exit(bool(e))
