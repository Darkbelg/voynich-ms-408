from corpus import *
from labels import assigned
def trials(rr):
    for r in rr:
        for j,k in sorted(r.trial):
            if k-j>2 and ok(r,j,k):yield r,j,r.strict[j:k]
if __name__=='__main__':
    rr=load()
    tri=list(trials(rr))
    for group in ('stars','water','ingredient','herbal','zodiac','wheels'):
        print(group,[(slug(t),n) for t,n in Counter(t for r,j,t in tri if r.d==group and (r.k=='ring' if group=='zodiac' else r.k=='line') and len(t)>=4).most_common(6)])
    for s in (4,7,74):
        print(s,'repeated',[(slug(t),n) for t,n in Counter(t for r,j,t in tri if r.s==s).most_common(5)])
    for reg in ('water','ingredient','zodiac'):
        print('Trial units shared with labels',reg)
        labels=[r.strict for r in rr if r.d==reg and r.k=='label' and ok(r,0,len(r.m)) and len(r.m)>=4]
        c=Counter(t for r,j,t in tri if r.d==reg and r.k!='label')
        print([(slug(t),n,c[t]) for t,n in Counter(labels).most_common() if c[t]][:15])
    print('Star heads',[(slug(t),n) for t,n in Counter(t for r,j,t in tri if j==0 and r.star).most_common(8)])
    print('Tandem',[(slug(t),n) for t,n in Counter(t for r,j,t in tri if r.d=='stars' and r.strict[j+len(t):j+2*len(t)]==t).most_common(8)])
