"""What is a picture match worth? Scores the control trials (or, with a key and pattern, other trials)."""
import csv, glob, json, sys
from collections import defaultdict
from pathlib import Path
A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / 'tools')); from check_trials import read
def answers(pat):
    R = defaultdict(list)
    for f in sorted(glob.glob(str(A / pat))):
        for r in read(f): R[r['tid']].append(r)
    return R
def key(f): return {r['tid']: r for r in csv.DictReader(open(A / f), delimiter='\t')}
def summary(rs, letter):
    """points for one letter from both readers, whether it is the clear first choice for both, the lower of the two"""
    p = [int(r[letter]) for r in rs]; first = [all(int(r[letter]) > int(r[x]) for x in 'ABCDEF' if x != letter) for r in rs]; over = [int(r[letter]) > int(r['none']) for r in rs]
    return p, all(first), all(f and o for f, o in zip(first, over)), min(p)
if __name__ == '__main__':
    R = answers('readers/trials/c[ab]-*.tsv')
    for name, f in (('names, two pictures a panel', 'design/lineups-deck.tsv'), ('single pictures', 'design/pairs-deck.tsv')):
        K = key(f); print('==', name)
        for t in sorted({k['truth'] for k in K.values()}):
            S = [summary(R[i], k['claimed']) for i, k in K.items() if k['truth'] == t and len(R[i]) == 2]; n = len(S)
            anyb = [any(summary(R[i], x)[2] for x in 'ABCDEF') for i, k in K.items() if k['truth'] == t and len(R[i]) == 2]
            print(f"  {t}: {n:3} trials | claimed panel first for both {sum(s[1] for s in S)/n:.2f}, first and above none for both {sum(s[2] for s in S)/n:.2f} | some panel first and above none for both {sum(anyb)/n:.2f} | mean points {sum(sum(s[0]) for s in S)/2/n:.0f} | lower score at least 30: {sum(s[3]>=30 for s in S)/n:.2f}, 50: {sum(s[3]>=50 for s in S)/n:.2f}, 70: {sum(s[3]>=70 for s in S)/n:.2f} | at most 5 for both: {sum(max(s[0])<=5 for s in S)/n:.2f}")
            m = [[r['model'] for r in R[i]] for i, k in K.items() if k['truth'] == t]; c = [k['claimed'] for k in K.values() if k['truth'] == t]
            print('       called one model: claimed panel by both', sum(all(x == y for x in q) for q, y in zip(m, c)), 'by one or both', sum(any(x == y for x in q) for q, y in zip(m, c)), '| another panel by either', sum(any(x not in ('none', y) for x in q) for q, y in zip(m, c)))
    for lo in (30, 40, 50, 60, 70, 80):
        good = bad = 0
        for f in ('design/lineups-deck.tsv', 'design/pairs-deck.tsv'):
            for i, k in key(f).items():
                for x in 'ABCDEF':
                    if len(R[i]) == 2 and min(int(r[x]) for r in R[i]) >= lo:
                        if k['truth'] in 'TCS' and x == k['claimed']: good += 1
                        else: bad += 1
        print(f'both readers give at least {lo}: right {good}, wrong {bad}, share right {good/max(1,good+bad):.2f}')
