"""Exploratory test of substitution of a triangular head for the hook."""
from test import *
V=('G64','G13.2','G1','G87');W=('G64','G13.2','G63','G87')
sites=(7,46,50,43,111,74,167,180)
out=[]
for variant in [V,W]:
    for l,i,mm in windows(all_lines,variant,True):
        n=mm[0].scan
        out.append(dict(first=variant[2],before=join(c.seq(l[max(0,i-5):i])),after=join(c.seq(l[i+4:i+9])),**loc(mm)))
save('two_slants',out)
for v in [V,W]:
    rows=[r for r in out if r['first']==v[2]]
    print(v[2],len(rows),len(set(r['scan'] for r in rows)),Counter(r['index_cut_after'] for r in rows))
    print('herbal',sum(r['scan'] in herb for r in rows),len(set(r['scan'] for r in rows if r['scan'] in herb)))
print('shared differing sequence')
pairs=[]
for i in range(-4,1):
    for j in range(4,9):
        for v in [V,W]:
            u=defaultdict(set)
            for l,k,mm in windows(all_lines,v,True):
                if k+i<0 or k+j>len(l): continue
                ext=l[k+i:k+j]
                if not all(m.certain for m in ext):continue
                u[c.seq(ext,False)].add(mm[0].scan)
            for u1,sc in u.items():
                if len({7,46,50}&sc)<2:continue
                pairs.append(dict(start=i,end=j,codes=join(u1),total_scans=len(sc),scans=join(sorted(sc))))
save('common',pairs)
print(*pairs,sep='\n')
