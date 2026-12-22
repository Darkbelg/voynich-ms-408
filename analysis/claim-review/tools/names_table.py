"""One row per working name with its drawings and verdicts: results/working-names.md and .tsv"""
import csv, re, collections, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]; rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
C = {r['id']: r for r in rd('design/claims.tsv')}; F = {r['id']: r for r in rd('results/final.tsv')}; PF = {r['claim']: r for r in rd('results/plant-final.tsv')}; N = collections.defaultdict(list)
for i in C:
    m = re.match(r'P(\d\d)-([HF]\d{3})$', i)
    if m: N[int(m[1])].append(i)
O = ['Ruled out', 'Weakened', 'Still plausible', 'Supported', 'Insufficient evidence', 'Not tested']; T = ['no', 'name', 'drawings', 'verdict', 'points of 100 (two readers)', 'rank of 138']; rows = []
for n in sorted(N):
    m = re.search(r'(?:depicts?|is) (?:a |an |the )?(.+?)\.?$', C[N[n][0]]['claim']); nm = m[1] if m else C[N[n][0]]['claim']
    rows.append([str(n), nm, '; '.join(f'{C[i]["subject"].split(" ", 1)[-1].split("(")[0].strip()} ({i[4:]})' for i in N[n]), '; '.join(F[i]['verdict'] for i in N[n]), '; '.join(PF.get(i, {}).get('points') or '-' for i in N[n]), '; '.join(PF.get(i, {}).get('rank_by_features') or '-' for i in N[n])])
open(A / 'results/working-names.tsv', 'w').write('\t'.join(T) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows))
c = collections.Counter(F[i]['verdict'] for n in N for i in N[n]); s = f'# The 71 working names and their {sum(c.values())} drawings\n\n[Compare ranks with flower colour](#colour-comparison) · [Nine plants reviewed in colour](../colour/README.md) · Number 72 is a plant family given for f56r. The project does not count it as a separate name.\n\n' + ', '.join(f'{c[v]} {v}' for v in O if c[v]) + '.\n\nThe points are what each of two readers gave the claimed plant in a line-up of six labelled medieval plants. The rank compares the coded features with 138 plant names; 1 is best.\n\n| ' + ' | '.join(T) + ' |\n|' + '---|' * len(T) + '\n' + ''.join('| ' + ' | '.join(r) + ' |\n' for r in rows)
sys.path.insert(0, str(A))
from colour.table import comparison
s += comparison()
open(A / 'results/working-names.md', 'w').write(s); print(len(rows), sum(c.values()), c)
