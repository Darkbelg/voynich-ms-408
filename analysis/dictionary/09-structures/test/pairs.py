"""Frozen continuation choice. Use prior automatic guides only, without map edits."""
from pathlib import Path
import json,csv,math,itertools
import numpy as np
from PIL import Image,ImageFilter
from collections import defaultdict
D=Path(__file__).resolve().parent
A=D/'../../08-concordance'
test=[i+j for i in [38,84,146,179,196] for j in range(4)]
def feature(im,b):
    # light local suppression of parchment texture, preserve aspect as a separate control
    x,y,a,d=b
    g=im.crop((x-14,y-14,a+14,d+14)).convert('L')
    s=np.asarray(g.filter(ImageFilter.BoxBlur(12)),dtype=float)-np.asarray(g.filter(ImageFilter.BoxBlur(1)))
    s=np.maximum(0,s[14:-14,14:-14]-12)
    z=np.asarray(Image.fromarray(s.astype('float32')).resize((24,10),Image.Resampling.BILINEAR)).ravel()
    return z/max(1e-6,np.linalg.norm(z))
def score(rows,scan):
    candidates=[]
    for group in rows.values():
        for i in range(0,len(group)-2,3):
            abc=group[i:i+3]
            if any(r['weak'] or not 68<=r['uv'][2]-r['uv'][0]<=300 for r in abc):continue
            if any(not 2<=b['uv'][0]-a['uv'][2]<=65 for a,b in zip(abc,abc[1:])):continue
            candidates.append(abc)
    taken=set()
    for i,abc in enumerate(candidates):
        if i in taken:continue
        a,b,c=abc
        w=lambda r:r['uv'][2]-r['uv'][0]
        opts=[(abs(w(b)-w(y)),j) for j,(x,y,z) in enumerate(candidates) if j>i and j not in taken and x['zone']==a['zone'] and x['guide']!=a['guide'] and abs(w(b)-w(y))<=25 and abs(b['uv'][1]-y['uv'][1])>135]
        if not opts:continue
        _,j=min(opts)
        taken.add(j)
        x,y,z=candidates[j]
        def match(f):
            delta=f(b)-f(y)
            return [float(np.dot(f(u)-f(v),delta)) for u,v in [(a,x),(c,z)]]
        left,right=match(lambda r:r['f'])
        l,r=match(lambda r:math.log(w(r)))
        yield [scan,*[t['id'] for t in (a,b,c,x,y,z)],left,right,left+right,l+r]
if __name__=='__main__':
    pages=json.loads((A/'atlas.js').read_text()[12:-2])
    with (D/'pairs.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow('scan left masked right left2 masked2 right2 from_left from_right both width'.split())
        for n in test:
            p=pages[n-1]
            zones={z['id']:z for z in p['regions']}
            data=json.loads((A/f' mapping/pages/{n}.js'.strip()).read_text().split('=',1)[1][:-2])
            rows=defaultdict(list)
            for k,items in itertools.groupby(data,key=lambda r:r['zone']):
                z=zones[k]
                if z['kind']!='box' or z['turn'] is None or min(z['turn'],360-z['turn'])>12:continue
                with Image.open(A/z['view']) as im:
                    for r in items:
                        r['f']=feature(im,r['uv'])
                        rows[r['line']].append(r)
            out.writerows(score(rows,n))
