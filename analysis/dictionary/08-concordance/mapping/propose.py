"""Reproduce the draft overlays used for visual review. Run before build.py."""
import csv, json, sys
from pathlib import Path
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

M = Path(__file__).resolve().parent
D = M.parent
O = (D/'../01-orientation').resolve()
sys.path.insert(0,str(O))
from geometry import to_source
pages = json.loads((D/'atlas.js').read_text()[12:-2])
regions = {r['id']:r for r in csv.DictReader(open(O/'all/regions.csv'))}
offsets = {r['id']:int(r['u_offset']) for r in csv.DictReader(open(O/'all/rings.csv'))}

def project(p, z, uv):
    a,b,c,d = uv
    k = z['id']
    u = np.linspace(a,c, max(2,(c-a)//12) if z['kind']=='ring' else 2) + offsets.get(k,0)
    x,y = to_source(regions[k],np.tile(u,2),np.repeat([b,d],len(u)))
    return [max(0,int(x.min())),max(0,int(y.min())),min(p['w'],int(np.ceil(x.max()))),min(p['h'],int(np.ceil(y.max())))]

def propose(p,z,g):
    W,H = z['w'], z['h']
    k = z['id']
    if z['kind']=='spiral' or k not in regions or not z['view']: return []
    gray = Image.open(D/z['view']).convert('L')
    assert gray.size==(W,H)
    blur = np.asarray(gray.filter(ImageFilter.BoxBlur(12)),dtype=np.int16)
    ink = (blur - np.asarray(gray.filter(ImageFilter.BoxBlur(1)),dtype=np.int16)>17)&(np.asarray(gray)<235)
    lines = []
    for i,(_,path,runs) in enumerate(g):
        x,y = np.array(path).T
        ys = np.interp(np.arange(W),x,y).round().astype(int)
        density = np.zeros(W,dtype=int)
        for a,b,*_ in runs: density[a:b] = 1
        sums = np.r_[0,density.cumsum()]
        cols = np.arange(W)
        score = sums[np.minimum(cols+122,W)]-sums[np.maximum(cols-122,0)]
        lines.append((i,ys,score,runs))
    out=[]
    for i,ys,score,runs in lines:
        groups=[]
        for a,b,*_ in runs:
            if b-a<3: continue
            mid = min(W-1,(a+b)//2)
            s = score[mid]
            if s<25 and W>260 and H>170: continue
            if any(j!=i and abs(y[mid]-ys[mid])<48 and t[mid]>s*1.25 for j,y,t,_ in lines): continue
            if not groups or a-groups[-1][-1][1]>19: groups.append([])
            groups[-1].append((a,b))
        for group in groups:
            weight = sum(b-a for a,b in group)
            if weight < (13 if W>270 else 6): continue
            a=max(0,group[0][0]-4)
            c=min(W,group[-1][1]+4)
            if c<=a: continue
            col = np.arange(a,c)
            y = ys[a:c]
            v = y + np.arange(-66,39)[:,None]
            count = (ink[v.clip(0,H-1),col] & (v>=0)&(v<H)).sum(1)
            live = np.where(count>=max(2,min(5,(c-a)//55)))[0]-66
            hi,lo = -15,14
            for t in live[live<hi][::-1]:
                if hi-t>7: break
                hi=int(t)
            for t in live[live>lo]:
                if t-lo>6: break
                lo=int(t)
            uv=[a,max(0,int(y.min())+hi-4),c,min(H,int(y.max())+lo+5)]
            b=project(p,z,uv)
            if b[2]<=b[0] or b[3]<=b[1]: continue
            out.append([k,i,uv,b,weight<26 or z['state']!='inspected',group])
    return out

def draft(n):
    p=pages[n-1]
    guides=json.loads((D/f'guides/{n}.js').read_text().split('=',1)[1][:-2])
    boxes=[]
    for z in p['regions']:
        boxes.extend(propose(p,z,guides.get(z['id'],[])))
    (M/f'proposals/{n}.json').write_text(json.dumps(boxes,separators=(',',':')))
    im=Image.open(D/p['frame']).convert('RGB')
    draw=ImageDraw.Draw(im)
    for _,_,_,b,weak,_ in boxes:
        draw.rectangle((b[0],b[1],b[2]-1,b[3]-1),outline='#eb6c09' if weak else '#008c9b',width=3)
    im.save(M/f'overlays/{n}.jpg',quality=88)
    print(n,len(boxes),flush=True)

if __name__=='__main__':
    todo=[int(a) for a in sys.argv[1:]] or [n for j in range(27) for a,b in [(1,26),(27,50),(51,74),(75,98),(99,120),(121,134),(135,154),(155,169),(170,189),(190,213)] if (n:=a+j)<=b and n!=3]
    for folder in ('overlays','proposals'): (M/folder).mkdir(exist_ok=True)
    with Pool(6) as pool: pool.map(draft,todo,chunksize=1)
