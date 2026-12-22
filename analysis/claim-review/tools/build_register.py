"""Give every merged claim a stable ID. Usage: build_register.py JOURNAL -> design/claims.tsv, history/dropped.tsv"""
import csv, json, re, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / 'tools'))
plants = (A.parents[1] / 'PLANTS.md').read_text(); w = plants[:plants.index('## Open drawings by batch')]
num = {}
for n, d in re.findall(r'^(\d+)\. .*?compare/([HF]\d{3})', w, re.M): num[d] = int(n)
rep = {'H037':10,'H009':13,'H010':8,'H112':72,'H121':8,'H040':2,'H091':21,'H122':36,'F133':44,'F205':57,'F162':8,'F150':64,'F153':8,'F203':3,'F204':1}
num.update(rep); assert len(num) == 86
lab, res = {}, []
for l in open(sys.argv[1]):
    d = json.loads(l)
    if d['type'] == 'started': lab[d['key']] = d.get('label', '')
    if d['type'] == 'result' and isinstance(d['result'], dict) and 'rows' in d['result']: res.append((lab[d['key']].split(':')[1], d['result']))
order = 'P1 P2 P3 P4 P5 R1 K1 V1 L1 S1 D1 D2 N1'.split(); res.sort(key=lambda x: order.index(x[0]))
S = lambda x: ' '.join((' || '.join(x) if isinstance(x, list) else x).split())
out, drop, seen, cnt = [], [], set(), {}
for key, r in res:
    for x in r['rows']:
        t = key[0]; ids = re.findall(r'\b[HF]\d{3}\b', x['subject'])
        if t == 'P' and ids and ids[0] in num and x['tier'] == 'A' and ('P%02d-%s' % (num[ids[0]], ids[0])) not in seen: cid = 'P%02d-%s' % (num[ids[0]], ids[0])
        elif t == 'P' and len(set(ids)) == 1 and ids[0] not in num and f'P-{ids[0]}' not in seen: cid = f'P-{ids[0]}'
        else: cnt[t] = cnt.get(t, 0) + 1; cid = f'{t}{cnt[t]:03d}' if t != 'P' else f'P-X{cnt[t]:02d}'
        assert cid not in seen, cid
        seen.add(cid); out.append([cid, t, x['tier']] + [S(x[k]) for k in 'subject claim status evidence_used best_rival other_rivals conflicts refs tier_reason merged_from'.split()])
    drop += [(d['eid'], key, S(d['why'])) for d in r['dropped']]
with open(A / 'design/claims.tsv', 'w') as f:
    c = csv.writer(f, delimiter='\t', lineterminator='\n'); c.writerow('id type tier subject claim prior_status evidence_used best_rival other_rivals conflicts refs tier_reason merged_from'.split()); c.writerows(out)
with open(A / 'history/dropped.tsv', 'w') as f:
    c = csv.writer(f, delimiter='\t', lineterminator='\n'); c.writerow(['eid', 'group', 'why']); c.writerows(drop)
allE = {r['eid'] for r in csv.DictReader(open(A / 'history/extracted.tsv'), delimiter='\t')}
used = {e for o in out for e in re.findall(r'E\d+', o[-1])} | {d[0] for d in drop}
print(len(out), 'rows', len(drop), 'dropped; records not accounted for:', len(allE - used), sorted(allE - used)[:40])
print('assigned drawings without a row:', [d for d in num if 'P%02d-%s' % (num[d], d) not in seen])
import collections; print(sorted(collections.Counter((o[1], o[2]) for o in out).items()))
