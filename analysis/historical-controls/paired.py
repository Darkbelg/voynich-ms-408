"""Post-hoc comparison of reader agreement. Run after score.py."""
import csv
from collections import defaultdict
from itertools import combinations


def read(name):
    with open(name+'.tsv', newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))


keys = {g['id']:g for g in read('key')}
groups = {(g['id'],g['reader']):g for g in read('groups')}
loc = defaultdict(list)
for t in read('aligned'):
    loc[t['id'],t['reader']].append(t)


def tight(i,reader):
    if i in ('07','08','10','22','28','29','33') or not loc[i,reader]:
        return False
    g = keys[i]
    tol = (int(g['right'])-int(g['left']))/(2*len(g['base']))
    return all(abs(float(t['x'])-x)<=tol for t,x in zip(loc[i,reader],map(int,g['centres'].split())))


for sample in 'AB':
    ids=[i for i,g in keys.items() if g['line'].startswith(sample) and g['scope'] in ('main','symbol')]
    agree=[i for i in ids if groups[i,'one']['observed']==groups[i,'two']['observed']]
    wrong=[i for i in agree if groups[i,'one']['observed']!=groups[i,'one']['expected']]
    shared=[i for i in ids if tight(i,'one') and tight(i,'two')]
    print(sample, 'eligible',len(ids),'same count',len(agree),'same count contrary to key',len(wrong),wrong)
    print('shared tight alignment',shared)
    for reader in ('one','two'):
        pairs=[(t['letter'],t['family']) for i in shared for t in loc[i,reader]]
        print(reader,len(pairs),'positions')
        for label,rows in [('split',pairs),('merge',[(b,a) for a,b in pairs])]:
            repeats=defaultdict(list)
            for x,y in rows:
                repeats[x].append(y)
            repeated={x:ys for x,ys in repeats.items() if len(ys)>1}
            different={x:sorted(set(ys)) for x,ys in repeated.items() if len(set(ys))>1}
            comparisons=[a!=b for ys in repeated.values() for a,b in combinations(ys,2)]
            print(label, f'{len(different)}/{len(repeated)} types, {sum(comparisons)}/{len(comparisons)} pairs',different)
