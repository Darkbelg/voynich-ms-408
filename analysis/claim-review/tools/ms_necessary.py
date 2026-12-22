"""Necessary features against the two blind descriptions of each claimed drawing. Writes results/plant-necessary.tsv"""
import csv
from blindid import A, load
from necessary import necessary, base
N = necessary(); use = {(r['plant'], r['column']): r for r in csv.DictReader(open(A / 'design/necessary.tsv'), delimiter='\t')}; ms = load('readers/ms/[ab]-*.tsv'); num = {int(r['name_no']): base(r['name']) for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}
extra = {14: 'moonwort', 22: 'masterwort', 24: 'bogbean', 27: 'butterbur', 34: 'moss', 42: 'artichoke or cardoon', 43: 'twinflower', 51: 'baneberry', 68: 'cypress'}; out = []
for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t'):
    if r['type'] != 'P' or len(r['id']) != 8 or not r['id'][1:3].isdigit(): continue
    k, d = int(r['id'][1:3]), r['id'][4:]; p = extra.get(k) or num[k]
    for (q, c), ok in N.items():
        if q != p: continue
        v = [x[c] for x in ms[d]]; w = [x.rstrip('?') for x in v]
        if any(x in 'hx' for x in w) or any(x in ok for x in w): continue
        u = use[p, c]; out.append((r['id'], p, c, ' '.join(sorted(ok)), '/'.join(v), u['pictures'], u['families'], u['contradicted'], u['use'] if int(u['pictures']) else 'no labelled picture'))
with open(A / 'results/plant-necessary.tsv', 'w') as f: f.write('claim\tplant\tfeature\tallowed\tseen by the two readers\tlabelled pictures\tfamilies\tcontradicted there\tuse\n' + ''.join('\t'.join(map(str, x)) + '\n' for x in out))
if __name__ == '__main__':
    for x in out: print(' | '.join(map(str, x)))
