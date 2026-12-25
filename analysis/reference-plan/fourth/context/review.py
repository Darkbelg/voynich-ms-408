"""Audit agreement, overlap and same-question comparisons on the saved tables."""
from pathlib import Path
import csv,re
from collections import Counter
d=Path(__file__).resolve().parent
def table(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
def data(name):
    rows=[r for r in table(d/name) if r['independent']=='1' and r['kind']!='short']
    out={(r['all_ink'], len(r['prefix'].split())):r for r in rows}
    assert len(out)==len(rows)
    return out
def score(rows):
    return len(rows),sum(r['left']==r['truth'] for r in rows),sum(r['common']==r['truth'] for r in rows)
def no_intersect(r):
    a,b=[{blocks[int(i)] for i in r[key].split()} for key in ('left_support','right_support')]
    return a.isdisjoint(b)
blocks={}
last=set()
with open(d.parents[2]/'dictionary/10-review/corpus/sources.csv') as f:
    for s in csv.DictReader(f):
        i=int(s['order'])
        names=set(re.findall(r'(\d+)[rv]',s['yale_label'])) if not 155<=i<=158 else {'85','86'}
        blocks[i]=blocks[i-1] if last&names else i
        last=names
with open(d.parents[2]/'dictionary/10-review/visual/symbols/current/locations.tsv') as f:
    index=blocks.copy()
    for r in csv.DictReader(f,delimiter='\t'):
        blocks[int(r['ink'])]=index[int(r['scan'])]
strict=data('index-strict.tsv')
pooled=data('index-pooled.tsv')
for group in ('two','more','both'):
    print(group,'questions neighbours opening')
    for lab,condition in [('all',lambda r:True),('G1 G87',lambda r:r['prefix']=='G1 G87'),('other',lambda r:r['prefix']!='G1 G87'),('disjoint',no_intersect),('disjoint other',lambda r:no_intersect(r) and r['prefix']!='G1 G87'),('without G13 truth',lambda r:'G13.' not in r['truth']),('not G13 guess',lambda r:'G13.' not in r['left'])]:
        print(lab,*score([r for r in strict.values() if condition(r) and (group=='both' or r['kind']==group)]))
    for lab,store in [('matched strict',strict),('matched pooled',pooled)]:
        print(lab,*score([store[k] for k in strict.keys()&pooled.keys() if group=='both' or store[k]['kind']==group]))
for n in [190002026,150005020,145032017]:
    print(n,[(r['truth'],r['left'],r['common'],no_intersect(r)) for r in strict.values() if int(r['ink'])==n])
