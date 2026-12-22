# reach of the ink above and below each star centre, same angular window for all 59 (labels stand at the sides)
import csv,statistics as st,math
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
R='./'
im=Image.open(R+'images/123_68r_1006196.tif').convert('RGB').split()[2]
P=130
res=[]
for r in csv.DictReader(open(R+'analysis/sky/challenge/centres.csv')):
    if r['panel']!='M': continue
    x,y=int(r['x_px']),int(r['y_px'])
    c=im.crop((x-P,y-P,x+P,y+P)).filter(ImageFilter.GaussianBlur(1.2));px=c.load();n=2*P
    bg=sorted(c.getdata())[int(.7*n*n)]
    for T in (30,):
        ink=lambda i,j:px[i,j]<bg-T
        seen=set();q=[(i,j) for i in range(P-14,P+15) for j in range(P-14,P+15) if ink(i,j)]
        seen=set(q)
        while q:
            i,j=q.pop()
            for a in(-2,-1,0,1,2):
                for b in(-2,-1,0,1,2):
                    k=(i+a,j+b)
                    if k not in seen and 0<=k[0]<n and 0<=k[1]<n and ink(*k): seen.add(k);q.append(k)
        up=dn=0
        for i,j in seen:
            dx,dy=i-P,j-P
            if abs(dx)<abs(dy)*.84:
                d=math.hypot(dx,dy)
                if dy<0:up=max(up,d)
                else:dn=max(dn,d)
    res.append((round((up+dn)/2,1),r['adjacent_short_run'],x,y,round(up),round(dn)))
L=[v for v in res if v[1] in('left','right')];N=[v for v in res if v[1] not in('left','right')]
print(len(L),len(N),'medians',st.median(v[0] for v in L),st.median(v[0] for v in N))
print('AUC',sum((a[0]>b[0])+.5*(a[0]==b[0]) for a in L for b in N)/len(L)/len(N))
for v in sorted(res,reverse=True):print(*v)
