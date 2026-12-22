"""Find possible repeats of the loops and low projecting tails of 799 and 813."""
from search import *
from concurrent.futures import ThreadPoolExecutor
def im(n):
    return prepare(image(n),2)
ex=im(4)
prototypes=[ex[1061:1100,560:582],ex[992:1043,1228:1254]]
def near(n):
    m=im(n)
    allowed=np.zeros(m.shape,'B')
    for (a,b,c,d),rot,r in maps[n]:
        if not rot:allowed[b//2:d//2,a//2:c//2]=1
    best=[]
    for j,temp in enumerate(prototypes):
        for s in (.86,1.04):
            t=cv.resize(temp,None,fx=s,fy=s)
            h,w=t.shape
            score=cv.matchTemplate(m,t,cv.TM_CCORR_NORMED)
            score*=allowed[h//2:h//2+score.shape[0],w//2:w//2+score.shape[1]]
            for _ in range(2):
                _,v,_,(x,y)=cv.minMaxLoc(score)
                best.append((round(v,5),n,x*2,y*2,(x+w)*2,(y+h)*2,j))
                score[max(0,y-h):y+h,max(0,x-w):x+w]=0
    return max(best)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        out=list(pool.map(near,range(5,207)))
    with open(HERE/'tails.csv','w') as f:
        c=csv.writer(f);c.writerow(['similarity','scan','x0','y0','x1','y1','referenceIndex'])
        c.writerows(sorted(out,reverse=True))
