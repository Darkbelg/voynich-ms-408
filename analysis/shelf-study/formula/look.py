from test import *
from PIL import Image
rows=load(True)
S,W=lines(rows,'strict')
F=frames(S,W)
targets=({16,22},{136,153},{144,195})
for key,v in F.items():
    if by_scan(v) not in targets:continue
    for s,g in v:
        print(span(s))
        for i,(r,j,k) in enumerate(s):
            print(' ' if 2<=i<len(s)-2 else '*',r.m[j][0],r.m[k-1][0],*r.strict[j:k],bbox(r.m[j:k]),r.e[k-1][:2])
        r=s[0][0]
        with Image.open(HERE.parents[2]/index[r.s-1]['file']) as im:
            x,y,a,b=bbox([m for q,j,k in s for m in q.m[j:k]])
            im.crop((max(x-260,0),y-170,min(a+220,im.width),b+170)).save(HERE/f'{r.s}-ink.png')
