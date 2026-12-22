"""Find lookalikes of f1r and f1v index entries. Every result needs image evidence."""
from pathlib import Path
import numpy as np, cv2 as cv, torch, torch.nn as nn, torch.nn.functional as F
import csv, json, time, sys, random, math
from PIL import Image
HERE=Path(__file__).resolve().parent
REVIEW=HERE.parent
ROOT=HERE.parents[3]
sources={int(r['order']):r for r in csv.DictReader(open(ROOT/'index.csv'))}
names=['Group 87','Group 75','Group 57','Group 54','Group 64','Group 63','Bare','Marked','Group 13','Group 3','Group 4','Crossed return','Group 7']
C=len(names)
cv.setNumThreads(1)
torch.set_num_threads(5)
def image(n):
    with Image.open(ROOT/sources[n]['file']) as im:
        return np.asarray(im.convert('L'))
def prepare(im,scale=3):
    # Local contrast for search only. Display always uses the unaltered colour original.
    g=cv.resize(im,None,fx=1/scale,fy=1/scale,interpolation=cv.INTER_AREA).astype('f')
    diff=cv.GaussianBlur(g,(0,0),4)-g
    return np.clip((diff-3)/(8+cv.blur(np.abs(diff),(25,25))),0,4)

def conv(a,b,stride=1,dilation=1):
    return nn.Sequential(nn.Conv2d(a,b,3,stride,dilation,dilation,bias=False),nn.BatchNorm2d(b),nn.ReLU())
class Locator(nn.Module):
    def __init__(self):
        super().__init__()
        self.stem=nn.Sequential(conv(1,16),conv(16,24,2),conv(24,32),conv(32,32))
        self.deep=nn.Sequential(conv(32,48,2),conv(48,64),conv(64,64),conv(64,64),conv(64,64))
        self.merge=nn.Sequential(conv(96,64),conv(64,64))
        self.head=nn.Conv2d(64,C+4,1)
        self.head.bias.data[:C].fill_(-3)
    def forward(self,x):
        a=self.stem(x)
        b=F.interpolate(self.deep(a),size=a.shape[-2:],mode='bilinear',align_corners=False)
        z=self.merge(torch.cat([a,b],1))
        return self.head(z),z

def annotations(n):
    saved=json.load(open(REVIEW/'decisions.json'))['decisions']
    items=[]
    for p in sorted((REVIEW/'pages').glob(f'{n:03}-*.json')):
        l=json.load(p.open())
        for i,k,(x,y,a,b),g,note in l['forms']:
            g=saved.get('ink-'+str(i),{}).get('label') or g
            if g in names and a-x<225:
                items.append(((x+a)/6,(y+b)/6,(a-x)/3,(b-y)/3,names.index(g)))
    return np.array(items,dtype='f')

def sample(im,ann,N=112):
    # Rotate and scale the continuous passage, keeping original boxes in the index.
    x,y=ann[random.randrange(len(ann)),:2]
    s=random.uniform(.78,1.22)
    A=cv.getRotationMatrix2D((float(x),float(y)),random.uniform(-7,7),s)
    A[0,0]*=random.uniform(.9,1.1)
    A[:,2]=np.random.uniform(N*.18,N*.82,2)-A[:,:2]@[x,y]
    piece=cv.warpAffine(im,A,(N,N))
    if random.random()<.25:piece=cv.GaussianBlur(piece,(3,3),random.uniform(.3,.8))
    piece*=random.uniform(.65,1.18)
    pos=(ann[:,:2]@A[:,:2].T+A[:,2])/2
    sel=((pos>=0)&(pos<N//2)).all(1)
    pos=pos[sel]; idx=(pos+.5).astype('i').clip(0,N//2-1)
    vals=ann[sel]
    z=np.zeros((C+5,N//2,N//2),'f')
    u,v=idx.T
    z[vals[:,4].astype('i'),v,u]=1
    z[C:C+2,v,u]=(pos-idx).T
    z[C+2:C+4,v,u]=np.log(vals[:,2:4].T*s/20)
    z[-1,v,u]=1
    return piece,z

def train(scans,steps,out):
    torch.manual_seed(19);random.seed(19);np.random.seed(19)
    data=[(prepare(image(n)),annotations(n)) for n in scans]
    print('Training examples',[(n,len(t)) for n,(_,t) in zip(scans,data)],flush=True)
    net=Locator().to(memory_format=torch.channels_last)
    opt=torch.optim.AdamW(net.parameters(),lr=.002)
    sch=torch.optim.lr_scheduler.OneCycleLR(opt,.003,total_steps=steps,pct_start=.1)
    t0=time.time()
    for i in range(steps):
        x,y=zip(*(sample(*random.choice(data)) for _ in range(12)))
        x=torch.from_numpy(np.stack(x))[:,None];y=torch.from_numpy(np.stack(y))
        pred,_=net(x)
        heat=pred[:,:C];truth=y[:,:C];p=heat.sigmoid()
        w=(1-truth-.85*(F.max_pool2d(truth,3,1,1)-truth))
        count=y[:,-1].sum().clamp(min=1)
        cls=(-(1-p).square()*F.logsigmoid(heat)*truth-p.square()*F.logsigmoid(-heat)*w).sum()/count
        reg=(F.smooth_l1_loss(pred[:,C:],y[:,C:C+4],reduction='none')*y[:,-1:]).sum()/count
        loss=cls+reg
        opt.zero_grad();loss.backward();opt.step();sch.step()
        if (i+1)%100==0 or i+1==steps:
            print(i+1,round(time.time()-t0,1),float(cls.detach()),float(reg.detach()),flush=True)
            torch.save(net.state_dict(),out)
if __name__=='__main__':train([int(n) for n in sys.argv[3:]],int(sys.argv[2]),sys.argv[1])
