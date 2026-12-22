"""check_judge.py FILE ids... : every claim answered once, with a known verdict and existing places"""
import csv, re, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]; P = A.parents[1]; H = 'id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split(); V = ['Ruled out', 'Weakened', 'Still plausible', 'Supported', 'Insufficient evidence', 'Not tested']
f = Path(sys.argv[1]); f = f if f.exists() else A / sys.argv[1]; want = sys.argv[2:]; err = []; L = open(f, encoding='utf-8').read().rstrip('\n').split('\n')
if L[0].split('\t') != H: err.append('header must be: ' + ' '.join(H))
R = [l.split('\t') for l in L[1:]]; seen = [r[0] for r in R]
for r in R:
    if len(r) != len(H): err.append(f'{r[0]}: {len(r)} cells, {len(H)} needed'); continue
    d = dict(zip(H, r))
    if d['verdict'] not in V: err.append(f'{r[0]}: verdict "{d["verdict"]}"')
    if d['confidence'] not in ('high', 'medium', 'low'): err.append(f'{r[0]}: confidence')
    if d['kind'] not in ('new', 're-observation', 'exploratory', 'record'): err.append(f'{r[0]}: kind')
    for c in H:
        if not d[c].strip(): err.append(f'{r[0]}: empty {c}')
    for p in d['places'].split(' ; '):
        m = re.match(r'(?:analysis|images|index|multispectral)[^\s(#]*', p.strip())
        if m and not (P / m.group(0)).exists(): err.append(f'{r[0]}: no such file {m.group(0)}')
        m = re.match(r'scan (\d+) box ([\d,. ]+)', p.strip())
        if m and len(m.group(2).strip().split(',')) != 4: err.append(f'{r[0]}: box needs x0,y0,x1,y1 in "{p}"')
for i in want:
    if seen.count(i) != 1: err.append(f'{i}: {seen.count(i)} rows')
err += [f'{i}: not in your batch' for i in seen if i not in want]; print('OK', len(R), 'rows') if not err else print('\n'.join(err[:40]))
