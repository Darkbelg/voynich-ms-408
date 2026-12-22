"""08. Native TIFF registration and masked features. Coordinates are half-open."""
import csv, hashlib, json, math
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw

def sha(b): return hashlib.sha256(b).hexdigest()
def rows(f): return list(csv.DictReader(open(f)))
def save(f,data):
    with open(f,'w') as stream:
        out=csv.DictWriter(stream,fieldnames=list(data[0]))
        out.writeheader()
        out.writerows(data)

def sources():
    split={int(r['scan']):r['group'] for r in rows('../10-checks/split.csv') if r['split']=='development'}
    nav={int(r['scan']):r for r in rows('../coordination/development-navigation.csv') if int(r['scan']) in split}
    idx={int(r['order']):r for r in rows('../../../index.csv') if int(r['order']) in split}
    result=[]
    for f in ['02-plants','06-text']:
        for r in rows('../'+f+'/coverage.csv'):
            s=int(r['scan'])
            if s not in split or s%2==0 or list(split.values()).count(split[s])!=2: continue
            if s in [75,77,93]: continue
            t=idx[s]
            W,H=int(t['width']),int(t['height'])
            assert list(map(int,[nav[s][k] for k in ['left','top','right','bottom']]))==[0,0,W,H]
            if f.startswith('02'):
                if not r['survey_boxes'] or r['known_whole_main_rows_unvisited']!='0': continue
                boxes=[list(map(int,b.split())) for b in r['survey_boxes'].split(' / ')]
            else:
                boxes=[[150 if s==191 else 0,int(b.split('-')[0]),W,int(b.split('-')[1])] for b in r['main_y_envelopes'].split()]
            if boxes:
                path='../../../'+t['file']
                assert sha(Path(path).read_bytes())==t['sha256']
                result.append(dict(scan=s,group=split[s],panel=nav[s]['panel'],file=path,url=t['yale_original_url'],sha256=t['sha256'],coverage='../'+f+'/coverage.csv',boxes=json.dumps(boxes)))
    return result

def masked(path):
    im=Image.open(path)
    W,H=im.size
    w=2*round(W/256)
    for x in range(0,W-14*w+1,14*w):
        im.paste(0,(x+6*w,0,x+8*w,H))
    return im.convert('L'),w

def peaks(a,w):
    # smooth the ink profile in each near triplet, then suppress competing peaks
    mask=a<.80*np.percentile(a,90)
    scores=np.convolve(mask.sum(1),np.ones(w+1),'same')
    ys=[]
    for y in np.argsort(-scores,kind='stable'):
        if scores[y]<.19*w*w: break
        if any(abs(y-u)<2*w for u in ys):continue
        lo=max(0,y-w//2)
        b=mask[lo:y+w//2+1]
        z=round(lo+float(np.where(b)[0].mean()))
        if b.sum(0).astype(bool).sum()>=w and b[:,:w].sum()>=.025*w*w and all(abs(z-u)>=2*w for u in ys): ys.append(z)
    return sorted(ys)

def locate(im,w,boxes,scan,group):
    candidates=[]
    for i,(l,t,r,b) in enumerate(boxes):
        for k in range(im.width//(14*w)):
            x=(14*k+7)*w
            if x-7*w<l or x+7*w>r:continue
            A=np.array(im.crop((x-4*w,t,x-w,b)))[:,::-1]
            B=np.array(im.crop((x+w,t,x+4*w,b)))
            L,R=peaks(A,w),peaks(B,w)
            for a in L:
                for d in R:
                    if abs(a-d)>w//2 or min(a,d)<1.5*w or max(a,d)+1.5*w>b-t:continue
                    y=round((a+d)/2)+t
                    rank=sha(f'08-v1|{scan}|{k}|{y}'.encode())
                    candidates.append(dict(scan=scan,group=group,box=i,block=k,x=x,y=y,w=w,left=a+t,right=d+t,rank=rank))
    return sorted(candidates,key=lambda v:v['rank'])

def tile(im,v):
    x,y,w=v['x'],v['y'],v['w']
    z=im.crop((x-4*w,y-w*2,x+4*w,y+w*2)).convert('RGB')
    p=ImageDraw.Draw(z)
    for u,h in [(3*w,v['left']),(5*w-10,v['right'])]:
        p.line((u,2*w+h-y,u+9,2*w+h-y),'cyan')
    return z

def overview(tiles):
    for j in range(0,len(tiles),100):
        z=Image.new('RGB',(5*204,20*96),'#333333')
        p=ImageDraw.Draw(z)
        for i,T in enumerate(tiles[j:j+100]):
            X,Y=i%5*204,i//5*96
            z.paste(T,(X+25,Y))
            p.text((X,Y+30),str(i+j))
        z.save(f'loc/{j//100}.png')
if __name__=='__main__':
    source=sources()
    save('sources.csv',source)
    records,tiles=[],[]
    for s in source:
        im,w=masked(s['file'])
        sites=locate(im,w,json.loads(s['boxes']),s['scan'],s['group'])
        print(s['scan'],len(sites))
        for v in sites:
            records.append(dict(n=len(records),**v))
            tiles.append(tile(im,v))
    save('candidates.csv',records)
    overview(tiles)
