from prepare import *
from collections import defaultdict
from geometry import rectangles
def box(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
old=defaultdict(list)
for r in read('../spans.tsv','\t'):
    old[r['scan'],r['reader']].append((box(r),r['line']))
def overlap(runs):
    for (s,p,r,b,l),seq in runs.items():
        rec=[box(v) for v in seq]
        x,y,z,w=zip(*rec)
        bounds=min(x),min(y),max(z),max(w)
        existing=[(v,n) for v,n in old[str(s),r] if v[0]<max(z) and v[2]>min(x) and v[1]<max(w) and v[3]>min(y)]
        if not existing:continue
        intersect=total=0
        for a,c,d,e,m in rectangles(bounds,[(v,1) for v,n in existing]+[(v,2) for v in rec]):
            if m&2:
                total+=(d-a)*(e-c)
                if m&1:intersect+=(d-a)*(e-c)
        if intersect*2>=total:
            yield [s,p,r,b,l,len(rec),*bounds,intersect,total,' '.join(sorted({n for v,n in existing}))]
if __name__=='__main__':
    runs=defaultdict(list)
    for k in sorted(work.glob('??/?.tsv')):
        if not k.with_suffix('.md').exists():continue
        for r in read(k,'\t'):runs[int(r['scan']),r['panel'],r['reader'],k.stem,r['line']].append(r)
    for r in overlap(runs):print(*r)
