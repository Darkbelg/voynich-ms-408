"""Generate visual candidates. No strings or transcription-derived features are used."""
from locate import *
from collections import defaultdict
import hashlib
maps=defaultdict(list)
for r in csv.DictReader(open(REVIEW.parent/'09-structures/boxes.csv')):
    maps[int(r['scan'])].append(([int(r[k]) for k in ('x0','y0','x1','y1')],int(r['clockwise'] or 0),r['box']))

def model(path):
    net=Locator()
    net.load_state_dict(torch.load(path,weights_only=True,map_location='cpu'))
    return net.to(memory_format=torch.channels_last).eval()

def check(n):
    r=sources[n];p=ROOT/r['file']
    if not p.exists():return False
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']

@torch.inference_mode()
def detect(net,pix,scale):
    h,w=pix.shape
    px=prepare(pix,scale)
    px=np.pad(px,((0,-px.shape[0]%4),(0,-px.shape[1]%4)))
    score,z=net(torch.tensor(px)[None,None])
    heat=score[:,:C].sigmoid()
    candidates=heat.amax(dim=1,keepdim=True)
    mask=(F.max_pool2d(candidates,5,1,2)==candidates)&(candidates>.16)
    v,u=mask[0,0].nonzero(as_tuple=True)
    val=score[0,C:,v,u].T.numpy()
    pos=(torch.stack([u,v],1).numpy()+val[:,:2])*2*scale+scale/2
    wh=np.exp(val[:,2:].clip(-1.45,1.3))*20*scale
    boxes=np.round(np.hstack([pos-wh/2,pos+wh/2])).astype('i').clip(0,[w,h,w,h])
    return boxes,heat[0,:,v,u].T.numpy(),z[0,:,v,u].T.numpy()

def turn(boxes,W,H,t):
    b=boxes.copy()
    for _ in range((t//90)%4):
        b=np.stack([H-b[:,3],b[:,0],H-b[:,1],b[:,2]],1)
        W,H=H,W
    return b

def tiles(net,piece,scale):
    # Limit peak memory on wide foldouts. Consolidation merges overlapping tile borders.
    chunks=[]
    for y in range(0,piece.shape[0],1850):
        for x in range(0,piece.shape[1],1850):
            l=max(0,x-125);t=max(0,y-125)
            b,p,z=detect(net,piece[t:y+1975,l:x+1975],scale)
            b+=np.array([l,t,l,t],dtype='i')
            centres=(b[:,:2]+b[:,2:])/2
            take=((centres>=[x,y])&(centres<[x+1850,y+1850])).all(1)
            chunks.append((b[take],p[take],z[take]))
    return [np.concatenate(values) for values in zip(*chunks)]

def search(net,n,scales):
    if not check(n): raise ValueError(n)
    pix=image(n);H,W=pix.shape
    result=[]
    for rot in sorted(set(r[1] for r in maps[n])):
        subset=[(i,r) for i,r in enumerate(maps[n]) if r[1]==rot]
        positions=np.array([i for i,r in subset])
        regions=np.array([r[0] for i,r in subset])
        left,top=np.maximum([0,0],regions[:,:2].min(0)-105)
        right,bottom=np.minimum([W,H],regions[:,2:].max(0)+105)
        # Work in the earlier map orientation only. Store Yale coordinates throughout.
        offset=np.array([left,top,left,top])
        piece=np.ascontiguousarray(np.rot90(pix[top:bottom,left:right],-(rot//90)))
        for scale in scales:
            if n < 158:
                bb,probs,z=detect(net,piece,scale)
            else:
                bb,probs,z=tiles(net,piece,scale)
            bb=turn(bb,piece.shape[1],piece.shape[0],-rot)+offset
            if len(bb)==0:continue
            for b,p,feat in zip(bb,probs,z):
                ix=(np.minimum(b[2:],regions[:,2:])-np.maximum(b[:2],regions[:,:2])).clip(min=0)
                cov=ix[:,0]*ix[:,1]/max(1,np.prod(b[2:]-b[:2]))
                j=cov.argmax()
                if cov[j]<.22:continue
                result.append((b,p,feat,positions[j],scale,float(cov[j])))
    return result

def consolidate(rows):
    if not rows:return []
    boxes=np.array([r[0] for r in rows]);scores=np.array([r[1] for r in rows])
    centres=(boxes[:,2:]+boxes[:,:2])/2
    sizes=boxes[:,2:]-boxes[:,:2]
    categories=scores.argmax(1)
    remaining=np.ones(len(rows),bool)
    output=[]
    for i in np.argsort(-scores.max(1)):
        if not remaining[i]:continue
        d=np.abs(centres-centres[i])
        neighbours=remaining & (d[:,0]<np.minimum(sizes[:,0],sizes[i,0])*.48) & (d[:,1]<np.minimum(sizes[:,1],sizes[i,1])*.45)
        remaining[neighbours]=False
        b,p,feat,j,scale,cov=rows[i]
        cats=np.where(neighbours)[0]
        support=len(set(rows[k][4] for k in cats if categories[k]==categories[i]))
        p=scores[cats].max(0)
        output.append([b,p,feat,j,scale,cov,support])
    return sorted(output,key=lambda r:(r[0][1]+r[0][3],r[0][0]))

def store(n,rows,folder):
    result=consolidate(rows)
    np.savez_compressed(folder/f'{n:03}.npz',b=np.array([r[0] for r in result],dtype='i').reshape(-1,4),
            p=np.array([r[1] for r in result],dtype='f').reshape(-1,C),z=np.array([r[2] for r in result],dtype='f').reshape(-1,64),
            meta=np.array([r[3:] for r in result],dtype='f').reshape(-1,4))
    return len(result)
if __name__=='__main__':
    folder=Path(sys.argv[2]);folder.mkdir(exist_ok=True,parents=True)
    net=model(sys.argv[1])
    for n in range(int(sys.argv[3]),int(sys.argv[4])+1):
        if (folder/f'{n:03}.npz').exists():continue
        if not (ROOT/sources[n]['file']).exists():
            print(n,'missing',flush=True);continue
        t=time.time()
        rows=search(net,n,[2.65,3.35])
        print(n,len(rows),store(n,rows,folder),round(time.time()-t,2),flush=True)
