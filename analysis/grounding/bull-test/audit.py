"""Audit the displayed parts, retaining their file order, all variants and all gaps."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import subprocess

HERE = Path(__file__).resolve().parent
WORDS = HERE.parents[1] / 'dictionary/10-review/visual/symbols/words.tsv'
A = ('G87', 'G3', 'G57', 'G8', 'G8', 'G9')
B = ('G87', 'G3', 'G2', 'G87', 'G63')
targets = dict(A=A, B=B, AB=A+B, BA=B+A)
with WORDS.open() as f:
    meta = {(int(r['scan']), int(r['word'])): r for r in csv.DictReader(f, delimiter='\t')}
raw = subprocess.check_output(['node', HERE.parent/'display.cjs', *map(str, range(1,214))], text=True)
pages, runs = defaultdict(list), defaultdict(list)
for line in raw.splitlines():
    m = line.split('\t')
    n, w = key = int(m[0]), int(m[1])
    runs[key].append(m)
    pages[n].append(m)
print('empty scans', sorted(set(range(1,214)) - pages.keys()))
print('parts/runs/tentative/unknown',sum(map(len,pages.values())), len(runs),
      sum(r[6]=='1' for ms in runs.values() for r in ms), sum(r[3]=='?' for ms in runs.values() for r in ms))
print('missing metadata', sorted(runs.keys()-meta.keys()))
print('old runs absent', len(meta.keys()-runs.keys()))
for n, page in pages.items():
    if len([1 for i,m in enumerate(page) if not i or m[1]!=page[i-1][1]]) != len(set(m[1] for m in page)):
        print('noncontiguous run(s)', n)
for name, pat in targets.items():
    counts = Counter()
    for n, page in pages.items():
        codes = tuple(m[3] for m in page)
        for i in range(len(page)-len(pat)+1):
            j = i + len(pat)
            if codes[i:j] != pat:
                if len(pat)==11 and codes[i:j].count('?')<=5 and all(x==y or x=='?' for x,y in zip(codes[i:j], pat)):
                    print(name, 'possible wildcard', n, page[i][1], page[j-1][1], codes[i:j])
                continue
            keys = list(dict.fromkeys((n,int(m[1])) for m in page[i:j]))
            rows = [meta.get(key) for key in keys]
            if None in rows:
                raise ValueError((name, 'unmapped', keys))
            if len(keys)==1:
                kind = 'whole' if len(runs[keys[0]])==len(pat) else 'embedded'
            else:
                kind = 'internal gap' if len(set(r['segment'] for r in rows))==1 else 'segment join'
            counts[kind]+=1
            if any(m[4] for m in page[i:j]):
                counts['variant']+=1
                print(name, kind, 'variant', keys, [m[4] for m in page[i:j] if m[4]])
            if any(m[6]=='1' for m in page[i:j]): counts['tentative']+=1
            if any(m[11]=='1' for m in page[i:j]): counts['feature']+=1
            if any(r['features'] or r['span'] or int(r['segment'])>=900 for r in rows): counts['flagged run']+=1
            if kind=='whole' and 'possible' not in (rows[0]['before'], rows[0]['after']): counts['whole, firm edges']+=1
            if len(pat)==11 or kind=='segment join':
                print(name, kind, [(r['word'],r['box'],r['before'],r['after']) for r in rows],
                      'parts', [len(runs[key]) for key in keys], 'variants', [m[4] for m in page[i:j]])
    print(name, dict(counts))
# Close the known zodiac bands, checking for extra windows across the chosen seam.
bands = defaultdict(list)
with (HERE.parent/'centres/rings.tsv').open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        bands[r['folio'],r['band']].extend(m[3] for m in runs[int(r['scan']), int(r['run'])])
print('circular bands',len(bands))
for band, codes in bands.items():
    for name, pat in targets.items():
        for k in range(1,len(pat)):
            if tuple(codes[-k:]+codes[:len(pat)-k])==pat: print(name, 'ring seam',band)
