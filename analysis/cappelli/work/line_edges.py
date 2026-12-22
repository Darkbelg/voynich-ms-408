#!/usr/bin/env python3
"""Line edges only: which sign group opens and closes a line segment, counting every run whatever its status.
A line edge is physical, so this does not depend on where the dictionary puts word breaks."""
import csv, collections, os
VIS = './analysis/dictionary/10-review/visual/symbols'
G = {'Group 1':'G1','Bare':'G2','Group 3':'G3','Group 4':'G4','Marked':'G5','Crossed return':'G6','Group 7':'G7',
     'Group 36005026':'G8','Group 30001014':'G9','Group 169008002':'G10','Group 13':'G13','Group 54':'G54',
     'Group 57':'G57','Group 63':'G63','Group 64':'G64','Group 75':'G75','Group 87':'G87','Group 296':'G296','Group 799':'G799'}
key = {r['ascii']: G.get(r['group'], 'other') for r in csv.DictReader(open(VIS + '/key.tsv'), delimiter='\t')}
def toks(a):
    out = []
    for t in a.split():
        t = t.rstrip('~')
        if t.startswith('['): t = t[1:3]
        out.append(key.get(t, 'unresolved'))
    return out
first = collections.Counter(); last = collections.Counter(); allc = collections.Counter(); nf = nl = 0
for r in csv.DictReader(open(VIS + '/words.tsv'), delimiter='\t'):
    if r['rotation'] != '0': continue
    t = toks(r['ascii'])
    if not t: continue
    allc.update(t)
    if r['before'] == 'start': first[t[0]] += 1; nf += 1
    if r['after'] == 'end': last[t[-1]] += 1; nl += 1
tot = sum(allc.values())
with open(os.path.dirname(os.path.abspath(__file__)) + '/line_edges.tsv', 'w') as f:
    f.write('code\tshare_of_all_signs\tshare_of_line_starts\tshare_of_line_ends\tline_starts\tline_ends\n')
    for g in list(G.values()) + ['unresolved', 'other']:
        f.write(f'{g}\t{allc[g]/tot:.3f}\t{first[g]/nf:.3f}\t{last[g]/nl:.3f}\t{first[g]}\t{last[g]}\n')
print('upright segments with a first run', nf, 'with a last run', nl, 'signs', tot)
