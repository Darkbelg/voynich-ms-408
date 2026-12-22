"""Batches of claims for the two judges. Prints JSON."""
import csv, json, re
from pathlib import Path
A = Path(__file__).resolve().parents[1]; R = list(csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)); pv = {i for r in csv.DictReader(open(A / 'results/pair-verdicts.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE) for i in re.findall(r'[RKS]\d{3}', r['claim'])}; done = {r['claim'] for f in ('plant-verdicts', 'plant-b') for r in csv.DictReader(open(A / f'results/{f}.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)}
todo = [r for r in R if r['tier'] in 'AB' and r['id'] not in done and r['id'] not in pv and not (r['type'] == 'N' and r['tier'] == 'A')]
B = []
for t in 'VLDSKRNP':
    x = [r['id'] for r in todo if r['type'] == t]; big = [i for i in x if (A / f'dossiers/{i}.md').stat().st_size > 25000]; x = [i for i in x if i not in big]; n = 13 if t in 'VLD' else 11
    if t == 'P': x += big; big = []
    B += [x[k:k + n] for k in range(0, len(x), n)] + [big[k:k + 4] for k in range(0, len(big), 4)]
B = [[x for x in b if x not in ('V001', 'V111', 'R044')] for b in B]; B = [b for b in B if b] + [['V001', 'V111']]
next(b for b in B if 'K061' in b).append('R044')
i = 0
while i < len(B):
    if len(B[i]) < 4 and i and B[i] != ['V001', 'V111'] and B[i][0][0] == B[i - 1][0][0]: B[i - 1] += B.pop(i)
    else: i += 1
if __name__ == '__main__': print(len(todo), len(B)); print(json.dumps(B, separators=(',', ':')))
