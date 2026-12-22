from test import *
from PIL import Image
for r in load(True):
    if (r.s,r.n) in [(51,6),(153,3),(63,13),(63,14),(154,28),(154,29),(194,8),(195,20)]:
        print(r.id)
        for j,k in r.groups:print(r.m[j][0],r.m[k-1][0],*r.strict[j:k],bbox(r.m[j:k]),r.e[k-1][:2])
        if (r.s,r.n) in [(63,14),(154,29)]:continue
        with Image.open(HERE.parents[2]/index[r.s-1]['file']) as im:
            x,y,a,b=bbox(r.m)
            im.crop((max(x-65,0),y-115,min(a+65,im.width),b+185)).save(HERE/f'{r.s}-row.png')
