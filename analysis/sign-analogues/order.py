"""Explore only the shapes suggested by the calendar. No numeral values assumed."""
from collections import Counter
import csv
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'handmer'))
from book import collect

trio = ('G54', 'G64', 'G75')
targets = [(x,) for x in trio + ('G1', 'G3', 'G4', 'G7')] + [('G1','G87')]
targets += list(permutations(trio,2)) + list(permutations(trio))
words, runs, segments = collect()
samples = {}
for name in ['horizontal','firm','other_pages','other_firm']:
    sample = {}
    for w,ms in runs.items():
        row = words[w]
        if not all(m['line'] is not None for m in ms):
            continue
        if 'firm' in name and (row['before'] not in ('clear','start') or row['after'] not in ('clear','end')):
            continue
        if 'other' in name and int(row['scan']) in {74,183}:
            continue
        sample[w] = tuple(m['code'] for m in ms)
    samples[name] = sample

with (HERE/'orders.tsv').open('w',newline='') as f, (HERE/'triples.tsv').open('w',newline='') as g:
    out = csv.writer(f, delimiter='\t',lineterminator='\n')
    loc = csv.writer(g, delimiter='\t',lineterminator='\n')
    out.writerow('sample runs groups hits pages whole prefix internal suffix'.split())
    loc.writerow('groups scan folio run first_ink last_ink position x0 y0 x1 y1 before after'.split())
    for name,sample in samples.items():
        for t in targets:
            c, pages = Counter(), set()
            k = len(t)
            for w,s in sample.items():
                for i in range(len(s)-k+1):
                    if s[i:i+k] != t:
                        continue
                    a,b = (i == 0), (i+k == len(s))
                    at = 'whole' if a and b else 'prefix' if a else 'suffix' if b else 'internal'
                    c[at] += 1
                    row = words[w]
                    pages.add(row['scan'])
                    if k == 3 and name == 'horizontal':
                        marks = runs[w][i:i+k]
                        x,y,r,d = zip(*(m['box'] for m in marks))
                        loc.writerow([' '.join(t),row['scan'],row['folio'],w,marks[0]['id'],marks[-1]['id'],
                                      at,min(x),min(y),max(r),max(d),row['before'],row['after']])
            out.writerow([name,len(sample),' '.join(t),sum(c.values()),len(pages),
                          c['whole'],c['prefix'],c['internal'],c['suffix']])
