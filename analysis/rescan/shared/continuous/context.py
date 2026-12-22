"""Look for context shared between a recorded exact match and a single substitution."""
from itertools import combinations
from collections import Counter
import json
from pathlib import Path
D=Path(__file__).resolve().parent
book=json.loads((D.parents[2]/'reading-book/readings.js').read_text().split('=',1)[1].strip().rstrip(';'))
hits=json.loads((D/'data.js').read_text().split('=',1)[1].strip().rstrip(';'))
lines={(p['scan'],k,n):[m for r in runs for m in r[5]] for p in book['pages'] for n,k,runs in p['lines']}
def pos(h):
    line=lines[h['scan'],h['kind'],h['row']]
    i=line.index(h['marks'][0])
    assert line[i:i+6]==h['marks']
    return [m[1] for m in line[:i]][::-1],[m[1] for m in line[i+6:]]
def same(a,b):
    num=0
    for x,y in zip(a,b):
        if x!=y or x=='?':break
        num+=1
    return num
pairs=[]
for a in hits:
    if a['position']:continue
    for b in hits:
        if b['layout']=='line break' or not b['position']:continue
        l,r=[same(x,y) for x,y in zip(pos(a),pos(b))]
        pairs.append((6+l+r,l,r,a['marks'][0][0],b['marks'][0][0],a['folio'],b['folio'],b['position']))
print('total pairs',len(pairs))
for pair in sorted(pairs,reverse=True)[:12]:print(*pair)
print('differences',Counter(p[0] for p in pairs))
src=lines[167,'line',12]
pivot=[m[1] for m in src[3:17]]
print('reference',pivot)
assert len(pivot)==14
for lo,hi in [(0,14),(2,14),(2,11),(0,11)]:
    pattern=pivot[lo:hi]
    print('range',lo,hi)
    found=[]
    for key,line in lines.items():
        codes=[m[1] for m in line]
        for j in range(len(line)-len(pattern)+1):
            segment=codes[j:j+len(pattern)]
            if all(x==y or i+lo==7 for i,(x,y) in enumerate(zip(segment,pattern))):
                found.append((*key,line[j][0],line[j+len(pattern)-1][0],segment[7-lo]))
    print(len(found),found[:10])
