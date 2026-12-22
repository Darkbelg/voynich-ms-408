import csv,math,random
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
B='./'
R=[r for r in csv.DictReader(open(B+'analysis/sky/challenge/centres.csv'))]
def hull(P):
    P=sorted(P)
    def h(Q):
        o=[]
        for p in Q:
            while len(o)>1 and (o[-1][0]-o[-2][0])*(p[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(p[0]-o[-2][0])<=0:o.pop()
            o.append(p)
        return o[:-1]
    return h(P)+h(P[::-1])
def area(H): return abs(sum(H[i-1][0]*H[i][1]-H[i][0]*H[i-1][1] for i in range(len(H))))/2
def inside(H,p): return all((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])>=0 for a,b in zip(H,H[1:]+H[:1]))
def stat(P):
    m=[min(math.dist(p,q) for j,q in enumerate(P) if j!=i) for i,p in enumerate(P)];M=sum(m)/len(m)
    return 2*M/math.sqrt(area(hull(P))/len(P)),min(m)/M
random.seed(1)
for p in 'LM':
    P=[(float(r['x_px']),float(r['y_px'])) for r in R if r['panel']==p];s=stat(P);H=hull(P);S=[]
    xs=[a for a,b in P];ys=[b for a,b in P]
    for _ in range(2000):
        Q=[]
        while len(Q)<len(P):
            q=(random.uniform(min(xs),max(xs)),random.uniform(min(ys),max(ys)))
            if inside(H,q):Q.append(q)
        S.append(stat(Q))
    print(p,len(P),s,'random mean R',sum(a for a,b in S)/2000,'share R>=',sum(a>=s[0] for a,b in S)/2000)
im=Image.open(B+'images/123_68r_1006196.tif').convert('RGB')
M=[r for r in R if r['panel']=='M']
for k in ('none','lab'):
    L=[r for r in M if (r['adjacent_short_run']=='none')==(k=='none')]
    W=Image.new('RGB',(9*200,((len(L)-1)//9+1)*200))
    for i,r in enumerate(L):
        x,y=int(r['x_px']),int(r['y_px']);c=im.crop((x-90,y-90,x+90,y+90)).resize((196,196));ImageDraw.Draw(c).text((3,3),r['number'],fill='red')
        W.paste(c,((i%9)*200,(i//9)*200))
    W.save(B+f'analysis/claim-review/packets/work/a30-m-{k}.jpg');print(k,len(L))
