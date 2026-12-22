"""python3 check_vq.py FILE W001 W002 ...  checks an answer file for the sheet VQ"""
import csv, re, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]; T = open(A / 'design/VQ.md').read(); C = {m[0]: m[1].split() for m in re.findall(r'\*\*(VQ\d+)\*\*[^\n]*\n  Codes, in the same order: `([^`]+)`', T)}
f, want = sys.argv[1], sys.argv[2:]; R = list(csv.DictReader(open(f), delimiter='\t')); err = []
if R and list(R[0]) != ['n', *C, 'what']: err.append('header must be: n ' + ' '.join(C) + ' what')
ids = [r['n'] for r in R]; err += [f'missing {x}' for x in want if x not in ids] + [f'not asked or double: {x}' for x in ids if x not in want or ids.count(x) > 1]
if not err:
    for r in R:
        for c, ok in C.items():
            for v in (r[c] or '').strip().split('+'):
                w = re.sub(r'\d+$', '', v.rstrip('?')) if c in ('VQ4', 'VQ5') and not v.rstrip('?') == 'swell1' else v.rstrip('?')
                if c == 'VQ4' and v.rstrip('?').startswith('swelln'): w = 'swelln'
                if c == 'VQ10': w = re.sub(r'^(multi|body|top)\d+$', r'\1', w)
                if w not in ok + ['h', 'x', 'u', 'n']: err.append(f"{r['n']} {c}: '{v}' is not one of {' '.join(ok)} h x u n")
        if not (r['what'] or '').strip(): err.append(r['n'] + ' what is empty')
print('\n'.join(err[:40]) if err else f'OK {len(R)} rows')
