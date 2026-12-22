from pathlib import Path
import csv,collections
def rows(p):
    p=Path(p)
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t' if p.suffix=='.tsv' else ',',fieldnames='scan panel target x0 y0 x1 y1 crop_x0 crop_y0 crop_x1 crop_y1 path'.split() if p.name=='addendum.csv' else None))
def bounds(r,p=''):return tuple(int(r[p+k]) for k in ('x0','y0','x1','y1'))
def contains(t,b):return t[0]<=b[0]<b[2]<=t[2] and t[1]<=b[1]<b[3]<=t[3]
def targets(r):
    p=Path('readers')/r
    return {d['target']:d for f in ['targets.csv','addendum.csv'] if (p/f).exists() for d in rows(p/f)}
if __name__=='__main__':
    for p in sorted(Path('readers').glob('*/*.tsv')):
        t=targets(p.parent.name);data=rows(p)
        seen=collections.Counter()
        missing=set(k for k in t if ('A' if k[-1]=='A' else 'C' if k=='93C' else 'D' if k=='103D' else 'B')==p.stem)
        for i,d in enumerate(data,2):
            k=d['line'].split('/')[0]
            if k not in t or None in d or None in d.values():print('invalid',p,i,d);break
            missing.discard(k)
            if not contains(bounds(t[k],'crop_'),bounds(d)):print('outside',p,i,d)
            seen[d['line'],d['order']]+=1
        print(p,len(data),'missing',missing,'duplicates',sum(v-1 for v in seen.values()),'outside target',sum(not contains(bounds(t[d['line'].split('/')[0]]),bounds(d)) for d in data if d['line'].split('/')[0] in t))
