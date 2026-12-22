"""Pair trials scored by the rule in AMENDMENTS B4. Writes results/pair-verdicts.tsv, one row per trial and claim."""
import csv, json, collections
from blindid import A
from score_trials import answers, key
C = {r['id']: r for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t')}; P = {r['pid']: r for r in csv.DictReader(open(A / 'design/questions/pairs-final.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)}
K = key('design/pairs-ms.tsv'); R = answers('readers/trials/x[ab]-*.tsv'); out = []
for t, k in K.items():
    m = json.loads(k['meta']); rs = R[t]; assert len(rs) == 2, t; L = k['claimed']; pts = [int(r[L]) for r in rs]; oth = [max((int(r[x]), x) for x in 'ABCDEF' if x != L) for r in rs]; non = [int(r['none']) for r in rs]; mod = [r['model'] for r in rs]
    first = all(p > o[0] and p > n for p, o, n in zip(pts, oth, non)); same_other = oth[0][1] == oth[1][1]
    plant = 'Supported' if first and min(pts) >= 50 else 'Weakened' if max(pts) <= 5 and all(o[0] > p for o, p in zip(oth, pts)) and same_other and min(o[0] for o in oth) > min(non) else 'miss' if max(pts) <= 5 else 'open'
    model = 'copied for both' if all(x == L for x in mod) else 'copied for one' if L in mod else '-'
    for pid in m['pids']:
        c = P[pid]['claim'] if pid in P else pid; out.append((c, pid, t, k['kind'], str(m['a']), str(m['b']), '/'.join(map(str, pts)), '/'.join(f'{o[1]}{o[0]}' for o in oth), '/'.join(map(str, non)), plant, model, ' || '.join(r['shared'] for r in rs), ' || '.join(r['reason'] for r in rs), C.get(c, {}).get('claim', '')[:150]))
out.sort()
with open(A / 'results/pair-verdicts.tsv', 'w') as f: f.write('claim\tpid\ttrial\tkind\ta\tb\tpoints\tbest_other\tnone\tplant\tmodel\tshared\treason\tclaim_text\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
if __name__ == '__main__':
    print(collections.Counter((r[3], r[9], r[10]) for r in out))
    for r in out: print(' | '.join((r[0], r[1], r[2], r[3][:12], r[4][-40:], r[5][-45:], r[6], r[7], r[8], r[9], r[10], r[13][:110])))
