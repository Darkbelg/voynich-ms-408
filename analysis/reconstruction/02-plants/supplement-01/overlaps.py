"""Check repeat exposure across two slivers. Original coordinates, integer shifts."""
from PIL import Image,ImageFilter
import csv,numpy as np
from pathlib import Path
targets={r['target']:r for p in Path('readers').glob('*/targets.csv') for r in csv.DictReader(open(p))}
def part(t,b):
    d=targets[t];a=int(d['crop_x0']);c=int(d['crop_y0'])
    x,y,X,Y=b
    with Image.open(d['path']) as im:
        assert 0<=x-a<X-a<=im.width and 0<=y-c<Y-c<=im.height
        return np.asarray(im.crop((x-a,y-c,X-a,Y-c)).convert('L').filter(ImageFilter.GaussianBlur(1)),float)
out=[]
for u,v,dx,dy,boxes in [
    ('75A','77A',-79,-35,[(2166,413,2214,459),(2168,488,2232,531),(2185,536,2290,592),(2208,732,2270,802),(2225,855,2265,932)]),
    ('92A','93B',-2642,-16,[(2900,482,2938,537),(2884,588,2938,650),(2910,802,2938,869),(2907,901,2938,945),(2893,1090,2938,1160)])]:
    for x,y,X,Y in boxes:
        p=part(u,(x,y,X,Y));p-=p.mean()
        def find(offset):
            w=20
            q=part(v,(x+dx-w,y+dy-w+offset,X+dx+w,Y+dy+w+offset))
            def score(i,j):
                a=q[j:j+Y-y,i:i+X-x];a=a-a.mean()
                return np.sum(a*p)/np.sqrt(np.sum(p*p)*np.sum(a*a))
            return max((score(i,j),dx+i-w,dy+j-w+offset) for i in range(2*w+1) for j in range(2*w+1))
        r,i,j=find(0)
        out.append([u,v,x,y,X,Y,i,j,round(r,3),round(find(-70)[0],3),round(find(70)[0],3)])
with open('repeat-check.csv','w') as f:
    w=csv.writer(f);w.writerow('view comparison x0 y0 x1 y1 dx dy correlation above_best below_best'.split());w.writerows(out)
