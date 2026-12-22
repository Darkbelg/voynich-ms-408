# extra excuses: (a) affine (free stretch and skew) by three-point hypotheses, (b) all 59 middle stars as targets for the 29 left stars, (c) faces roughly in place with local slack
import random,sys,math
src=open('./analysis/claim-review/packets/work/ch-x-ro-1/fit.py').read().split("rng=random.Random(1)")[0]
exec(src)
D=[(int(r['x']),int(r['y'])) for r in d if r['panel']=='2']
def field(rng,n,cx=1216,cy=1690,R=1080,H=900,m=200):
    out=[];k=0
    while len(out)<n:
        x=rng.uniform(cx-R,cx+R);y=rng.uniform(cy-H,cy+H);k+=1
        if k>20000: out=[];k=0
        if (x-cx)**2+(y-cy)**2<R*R and all((x-u)**2+(y-v)**2>m*m for u,v in out): out.append((x,y))
    return out
def affine(B,A,t,rng,n):
    best=0
    # start near identity/turn/mirror: match triples whose shape distortion is limited
    for _ in range(n):
        p=rng.sample(B,3);q=rng.sample(A,3)
        x1,y1=p[1][0]-p[0][0],p[1][1]-p[0][1];x2,y2=p[2][0]-p[0][0],p[2][1]-p[0][1]
        det=x1*y2-x2*y1
        if abs(det)<250000: continue
        u1,v1=q[1][0]-q[0][0],q[1][1]-q[0][1];u2,v2=q[2][0]-q[0][0],q[2][1]-q[0][1]
        a=(u1*y2-u2*y1)/det;b=(x1*u2-x2*u1)/det;c=(v1*y2-v2*y1)/det;e=(x1*v2-x2*v1)/det
        dt=abs(a*e-b*c);s=a*a+b*b+c*c+e*e
        if not .5<dt<1.8 or s>2.6*dt: continue
        P=[(a*(x-p[0][0])+b*(y-p[0][1])+q[0][0],c*(x-p[0][0])+e*(y-p[0][1])+q[0][1]) for x,y in B]
        cnt=0
        for X,Y in P:
            for w,z in A:
                if abs(X-w)<=t and abs(Y-z)<=t and (X-w)**2+(Y-z)**2<=t*t: cnt+=1;break
        if cnt>best: best=max(best,matchn(P,A,t))
    return best
N=250000
r=random.Random(5)
print('affine 24->29 tol 93 real',affine(B,A,93,random.Random(2),N),'random',sorted(affine(field(r,24),A,93,random.Random(2),N) for _ in range(5)),flush=True)
S=[(1.15*x+.1*y+r.gauss(0,45),.9*y+r.gauss(0,45)) for x,y in r.sample(A,24)]
print('affine planted stretched copy',affine(S,A,93,random.Random(2),N),flush=True)
# 29 left stars onto all 59
print('29 left -> 59 middle, tol 60: real',simsearch(D,A,60,random.Random(1),25),'random',sorted(simsearch(D,field(r,29),60,random.Random(1),25) for _ in range(5)),flush=True)
