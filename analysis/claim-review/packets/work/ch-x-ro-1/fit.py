import csv,random,math,sys
lab={7,9,11,13,17,19,20,23,26,27,29,30,34,38,39,40,43,45,46,47,48,50,52,53}
d=list(csv.DictReader(open('./analysis/sky/positions.csv')))
A=[(int(r['x']),int(r['y'])) for r in d if r['panel']=='1']
B=[(int(r['x']),int(r['y'])) for r in d if r['panel']=='2' and int(r['id']) in lab]
print(len(A),len(B),sum(r['panel']=='2' for r in d))
def matchn(P,A,t):
    t2=t*t;E=[[k for k,a in enumerate(A) if (a[0]-p[0])**2+(a[1]-p[1])**2<=t2] for p in P]
    own={}
    def aug(j,s):
        for k in E[j]:
            if k in s: continue
            s.add(k)
            if k not in own or aug(own[k],s): own[k]=j;return True
        return False
    return sum(aug(j,set()) for j in range(len(P)) if E[j])
def simsearch(A,B,t,rng,n):
    # two-point hypotheses: similarity with free scale .75-1.35, turn, shift, mirror
    best=0;Bc=[complex(*b) for b in B];Ac=[complex(*a) for a in A]
    for flip in (0,1):
        C=[z.conjugate() for z in Bc] if flip else Bc
        for i in range(len(C)):
            for j in range(len(C)):
                if i==j or abs(C[i]-C[j])<700: continue
                for _ in range(n):
                    p,q=rng.sample(Ac,2)
                    m=(p-q)/(C[i]-C[j])
                    if not .75<abs(m)<1.35: continue
                    P=[(m*(z-C[i])+p) for z in C]
                    # quick count
                    c=sum(any(abs(z-a)<=t for a in Ac) for z in P)
                    if c>best:
                        c=matchn([(z.real,z.imag) for z in P],A,t)
                        best=max(best,c)
    return best
rng=random.Random(1)
def field(rng,A,n):
    # random stars with same min distance inside left-field circle
    cx,cy,R=1216,1690,1080;out=[]
    while len(out)<n:
        x=rng.uniform(cx-R,cx+R);y=rng.uniform(cy-900,cy+900)
        if (x-cx)**2+(y-cy)**2<R*R and all((x-u)**2+(y-v)**2>200**2 for u,v in out): out.append((x,y))
    return out
n=60
for t in (93,60):
    real=simsearch(A,B,t,random.Random(1),n)
    # control 1: random B fields; control 2: B planted copy with jitter (power)
    ctl=[simsearch(A,field(rng,A,24),t,random.Random(1),n) for _ in range(12)]
    pw=[]
    for _ in range(4):
        S=rng.sample(A,24); th=rng.uniform(0,6.28);c,s=math.cos(th),math.sin(th)
        pw.append(simsearch(A,[(c*x-s*y+rng.gauss(0,45),s*x+c*y+rng.gauss(0,45)) for x,y in S],t,random.Random(1),n))
    print('tol',t,'real',real,'random fields',sorted(ctl),'planted loose copies',pw,flush=True)
