"""Checks the register: every claim once, allowed verdicts, every local picture, file and note present, boxes inside the scan, links of the main pages."""
import csv, json, re, sys, collections, urllib.parse
from pathlib import Path
csv.field_size_limit(10**8); A = Path(__file__).resolve().parents[1]; P = A.parents[1]; bad = []
rd = lambda p: list(csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE)); C = {r['id']: r for r in rd(A / 'design/claims.tsv')}; R = rd(A / 'register/claims.tsv')
IX = {int(r['order']): r for r in csv.DictReader(open(P / 'index.csv'))}; V = {'Ruled out', 'Weakened', 'Still plausible', 'Supported', 'Insufficient evidence', 'Not tested'}
if sorted(r['id'] for r in R) != sorted(C): bad.append('claims missing or double')
for r in R:
    if r['verdict'] not in V: bad.append(f'{r["id"]} verdict {r["verdict"]}')
    if r['claim'] != re.sub(r'[\t\n\r]+', ' ', C[r['id']]['claim']): bad.append(f'{r["id"]} claim text differs')
    if r['tier'] in 'AB' and r['verdict'] == 'Not tested' and len(r['why']) < 15: bad.append(f'{r["id"]} no reason')
    if r['verdict'] in ('Supported', 'Ruled out', 'Weakened', 'Still plausible') and '-' in (r['why'], r['observations']): bad.append(f'{r["id"]} why or observations empty')
    for m in re.finditer(r'scan (\d+) box ([\d.]+),([\d.]+),([\d.]+),([\d.]+)', r['places']):
        s = int(m[1]); b = [float(x) for x in m.groups()[1:]]
        if s not in IX: bad.append(f'{r["id"]} scan {s}'); continue
        w, h = int(IX[s]['width']), int(IX[s]['height'])
        if not (0 <= b[0] < b[2] <= w + 2 and 0 <= b[1] < b[3] <= h + 2): bad.append(f'{r["id"]} box outside scan {m[0]} ({w}x{h})')
D = json.loads((A / 'register/data.js').read_text()[len('window.CLAIMS='):].rstrip().rstrip(';')); n = 0
for d in D:
    for x in d['pics']:
        for k in ('img', 'src'):
            if x[k]:
                n += 1
                if not (A / 'register' / x[k]).exists(): bad.append(f'{d["id"]} {k} {x[k]}')
    if d['tier'] != 'C' and not (A / f'dossiers/{d["id"]}.md').exists(): bad.append(d['id'] + ' no dossier')
for f in [A / 'REPORT.md', A / 'README.md', A / 'REPORT.html', A / 'README.html', A / 'register/index.html']:
    if not f.exists(): bad.append(f'missing {f.name}'); continue
    for u in re.findall(r'\]\(([^)\s]+)\)|(?:href|src)="([^"]+)"', f.read_text()):
        u = urllib.parse.unquote((u[0] or u[1]).split('#')[0])
        if u and not re.match(r'https?:|mailto:|data:', u):
            n += 1
            if not (f.parent / u).exists(): bad.append(f'{f.name}: {u}')
print(collections.Counter(r['verdict'] for r in R)); print(n, 'local links looked at,', len(bad), 'problems'); print('\n'.join(bad[:60])); sys.exit(bool(bad))
