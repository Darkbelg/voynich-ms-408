"""List short observations without an intersecting box by the counterpart.
No identification of forms or equality is implied by box intersection."""
from prepare import *
from collections import defaultdict
sides={int(c['scan']):[c['reader_a'],c['reader_b']] for c in coverage}
boxes=defaultdict(list)
def key(r):
    s=int(r['scan'])
    return s,r['reader']
def box(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def touches(rects,x,y,z,w):
    return any(a<z and x<c and b<w and y<d for a,b,c,d in rects)
new=read('new-spans.tsv','\t')
for r in new+read('../spans.tsv','\t'):
    boxes[key(r)].append(box(r))
fields='scan panel reader line order x0 y0 x1 y1'.split()
singles=[]
for r in new:
    s,reader=key(r)
    other=next(a for a in sides[s] if a!=reader)
    if not touches(boxes[s,other],*box(r)):
        singles.append([r[f] for f in fields])
table('single-reader.tsv',fields,singles)
print(len(singles),'new boxes with no intersection in either pass by the other reader')
