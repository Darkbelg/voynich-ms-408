"""Pure masked-image features. No label, text or target input."""
from choose import *

def present(a,w):
    pts=set(zip(*np.where(a)))
    while pts:
        blob=[pts.pop()]
        for y,x in blob:
            for j in range(y-1,y+2):
                for i in range(x-1,x+2):
                    if (j,i) in pts:
                        pts.remove((j,i))
                        blob.append((j,i))
        if max(np.ptp(blob,axis=0))+1>=w/8: return 1
    return 0

def side(im,v,d,shift):
    w,x=v['w'],v['x']
    y=v['left'] if d=='inc' else v['right']
    a=np.asarray(im.crop((x-7*w,y-w,x-w,y+w)))[:,::-1] if d=='inc' else np.asarray(im.crop((x+w,y-w,x+7*w,y+w)))
    assert a.shape==(2*w,6*w)
    q=(w+2)//4 if shift else 0
    cuts=[0,w+q,2*w+q,3*w,4*w+q,5*w+q,6*w]
    bands=[]; centers=[]; blanks=[]; coord=[]
    for j,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        patch=a[:,lo:hi]
        ink=patch<.80*np.percentile(patch,90)
        bands.extend(ink.reshape(4,w//2,-1).mean((1,2)).tolist())
        if not j: copy=present(ink[:w//2],w)
        if j<3:
            centers.append(np.where(ink)[0].mean()/w if ink.any() else None)
            coord.append((lo+hi)/(2*w))
            blanks.extend(~ink.any(0))
    changes=[b-a if a is not None and b is not None else 0 for a,b in zip(centers,centers[1:])]
    p=[(u,h) for u,h in zip(coord,centers) if h is not None]
    slope=0
    if len(p)>1:
        u,h=np.array(p).T
        slope=((u-u.mean())@h)/((u-u.mean())@u)
    best=gap=0
    for b in blanks:
        gap=gap+1 if b else 0
        best=max(best,gap)
    layout=[x/im.width,(v['left']+v['right'])/(2*im.height),slope,*changes,best/w]
    return dict(local=bands[:12],layout=layout,far=bands[12:],copy=copy)

def extract(im,v):
    result={'id':v['id'],'group':v['group']}
    for typ in ['main','shift']:
        result[typ]={d:side(im,v,d,typ=='shift') for d in ['inc','dec']}
    return result

def vector(v):
    return sum([v['main'][d]['local']+v['main'][d]['far'] for d in ['inc','dec']],[])

def distances(F,train,dev=False):
    nearest=[]
    for v in F:
        z=np.array(vector(v))
        distances=[(float(np.linalg.norm(z-vector(t))),t['id']) for t in train if not dev or v['group']!=t['group']]
        dist,ref=min(distances)
        nearest.append(dict(id=v['id'],dist=dist,ref=ref))
    nearest.sort(key=lambda t:(t['dist'],t['id']))
    return [dict(**v,remove=int(i<len(F)//10)) for i,v in enumerate(nearest)]

if __name__=='__main__':
    V=readnum('map.csv')
    F=[]
    for s in rows('sources.csv'):
        im,w=masked(s['file'])
        for v in V:
            if v['scan']==int(s['scan']):
                assert v['w']==w and v['x']==(14*v['block']+7)*w
                F.append(extract(im,v))
    assert len(set(v['id'] for v in F))==len(V)
    Path('features.json').write_text(json.dumps(F,allow_nan=False))
    save('distances.csv',distances(F,F,True))
