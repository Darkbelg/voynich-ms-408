"""Function profiles of functions-final.tsv on the control objects and on the MS 408 members. A profile may carry a verdict only if it fits at least 70 % of its own class and at most 15 % of the rest."""
import csv, re
from pathlib import Path
A = Path(__file__).resolve().parents[1]; rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
def codes(s): return {('swell1' if x.startswith('swell1') else re.sub(r'\d+$', '', x.rstrip('?')) if not x.startswith('handle') else x.rstrip('?')) for x in s.split('+')}
V = rd('results/vq.tsv'); O = {r['id']: r for r in rd('design/object-controls.tsv')}
def get(v, q, i): return codes(v[q].split(' / ')[i])
def container(v, i): return bool(get(v, 'VQ2', i) & {'open', 'lifted'} or get(v, 'VQ9', i) & {'wall', 'level', 'things'})
def has(v, i, q, *c): return bool(get(v, q, i) & set(c))
P = {'V070 albarello profile': (lambda v, i: has(v, i, 'VQ13', 'straight', 'pinched') and has(v, i, 'VQ22', 'ownline', 'runson') and has(v, i, 'VQ16', 'none', 'insiderim', 'tied') and not has(v, i, 'VQ16', 'overhang'), lambda k: k == 'albarello or pharmacy jar', range(19, 42), 16),
     'V072 turned wooden box': (lambda v, i: has(v, i, 'VQ16', 'overhang') or has(v, i, 'VQ22', 'ownline'), lambda k: k == 'turned wooden box', range(19, 42), 16),
     'V078 candlestick': (lambda v, i: (has(v, i, 'VQ17', 'spike') or has(v, i, 'VQ2', 'open') and has(v, i, 'VQ21', 'third')) and not container(v, i), lambda k: k.startswith('cande') or k == 'candlestick', (15, 18, 44, 45), 1),
     'V093 church vessel': (lambda v, i: has(v, i, 'VQ5', 'stemfoot') and has(v, i, 'VQ2', 'lid', 'lifted') and (has(v, i, 'VQ17', 'cross') or has(v, i, 'VQ18', 'present')), lambda k: k.startswith('church'), (3, 8, 13, 16), 1),
     'V094 covered cup': (lambda v, i: has(v, i, 'VQ5', 'stemfoot') and has(v, i, 'VQ2', 'lid', 'lifted'), lambda k: k == 'covered cup' or 'ciborium' in k, range(1, 19), 12),
     'V095 distillation gear': (lambda v, i: has(v, i, 'VQ7', 'spout') or has(v, i, 'VQ8', 'tube'), lambda k: k in ('distillation gear', 'furnace'), list(range(1, 19)) + list(range(42, 46)), 15),
     'container': (container, lambda k: None, range(1, 46), 45)}
M = {v['id']: v for v in V if v['set'] == 'ms'}; ctl = [v for v in V if v['set'] == 'control']; rows = []
for n, (f, own, mem, need) in P.items():
    o = [v for v in ctl if (O[v['id']]['container'] == 'yes' if n == 'container' else own(O[v['id']]['kind']))]; r = [v for v in ctl if v not in o]; both = lambda L: sum(f(v, 0) and f(v, 1) for v in L)
    lic = both(o) >= (.8 if n == 'container' else .7) * len(o) and both(r) <= .15 * len(r); ms = [i for i in mem if f'O-V{i:02}' in M]; fit = [f'V{i:02}' for i in ms if f(M[f'O-V{i:02}'], 0) and f(M[f'O-V{i:02}'], 1)]; one = [f'V{i:02}' for i in ms if f(M[f'O-V{i:02}'], 0) != f(M[f'O-V{i:02}'], 1)]
    rows.append((n, f'{both(o)} of {len(o)}', f'{both(r)} of {len(r)}', 'yes' if lic else 'no', len(ms), need, len(fit), ' '.join(fit), ' '.join(one)))
open(A / 'results/objects.tsv', 'w').write('profile\town_class_fit_by_both\tother_controls_fit_by_both\tmay_carry_a_verdict\tmembers\tneeded\tfit_for_both\twhich\tfit_for_one\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows))
for r in rows: print(' | '.join(map(str, r)))
