"""python3 check_trials.py FILE.tsv TID ...  columns: tid A B C D E F none model shared known reason"""
import csv, sys
C = 'tid A B C D E F none model shared known reason'.split()
def read(f): return list(csv.DictReader(open(f), delimiter='\t', quoting=csv.QUOTE_NONE))
if __name__ == '__main__':
    R = read(sys.argv[1]); err = []
    if not R or list(R[0]) != C: err.append('header must be: ' + ' '.join(C))
    else:
        for r in R:
            try: s = sum(int(r[k]) for k in 'ABCDEF') + int(r['none'])
            except Exception: err.append(r['tid'] + ': points must be whole numbers'); continue
            if s != 100: err.append(f"{r['tid']}: points add up to {s}")
            if r['model'] not in 'A B C D E F none'.split(): err.append(f"{r['tid']}: model must be one letter or none")
        have = [r['tid'] for r in R]; err += [f'missing {t}' for t in sys.argv[2:] if t not in have] + [f'twice {t}' for t in set(have) if have.count(t) > 1]
    print('\n'.join(err) if err else f'OK {len(R)} rows'); sys.exit(bool(err))
