"""Turn the claim readers' structured returns into tables. Usage: collect_claims.py JOURNAL"""
import json, sys, csv, collections
from pathlib import Path
H = Path(__file__).resolve().parents[1] / 'history'
lab, res = {}, []
for l in open(sys.argv[1]):
    d = json.loads(l)
    if d['type'] == 'started': lab[d['key']] = d.get('label')
    if d['type'] == 'result' and isinstance(d['result'], dict): res.append((lab.get(d['key']) or d['agentId'], d['result']))
def cell(x): return ' || '.join(x) if isinstance(x, list) else str(x)
def write(name, cols, rows):
    with open(H / name, 'w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(cols)
        for r in rows: w.writerow([' '.join(cell(v).split()) for v in r])
C = 'type subject claim origin first_proposer status evidence_used rivals conflicts refs'.split()
rows = [(f'E{i:03d}', a, *[c[k] for k in C]) for i, (a, c) in enumerate(((a, c) for a, r in res for c in r['claims']), 1)]
write('extracted.tsv', ['eid', 'area'] + C, rows)
write('recorded-counts.tsv', ['area', 'what', 'value', 'origin'], [(a, c['what'], c['value'], c['origin']) for a, r in res for c in r['counts']])
write('corrections.tsv', ['area', 'correction'], [(a, c) for a, r in res for c in r['corrections']])
write('local-sources.tsv', ['area', 'what', 'path', 'url', 'note'], [(a, s['what'], s['path'], s['url'], s['note']) for a, r in res for s in r['sources']])
print(collections.Counter((r[1], r[2]) for r in rows)); print(len(rows), 'claims'); 
for a, r in res: print(a, '|', r['notes'][:500])
