"""Check the geometry and explicit links of an unpublished reader file."""
import csv
import json
import sys
from pathlib import Path
from indexing import VISUAL, read_passage

def check(n):
    atlas = json.loads((VISUAL/'index.json').read_text())
    with (VISUAL.parents[3]/'index.csv').open() as f:
        atlas['scans']={s['order']:{k:int(s[k]) for k in ('width','height')} for s in csv.DictReader(f)}
    lines,words = read_passage(VISUAL/'readings'/f'{int(n):03d}.txt',atlas)
    pool = {r[0] for r in words} | {r[0] for r in json.loads((VISUAL/'words.json').read_text())}
    for s,record in json.loads((VISUAL/'batches.json').read_text()).items():
        if int(s) != int(n) and not record.get('unwritten'):
            _,prior = read_passage(VISUAL/'readings'/f'{int(s):03d}.txt',atlas)
            pool.update(r[0] for r in prior)
    for wid,*_,family in words:
        if family == 'Held aside':
            continue
        if int(family.split()[1]) not in pool:
            raise ValueError(f'{wid} references missing {family}')
    print(n,len(lines),'segments',len(words),'words',sum(len(l['forms']) for l in lines),'locations')

if __name__ == '__main__':
    for n in sys.argv[1:]:
        check(n)
