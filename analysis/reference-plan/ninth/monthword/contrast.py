"""Follow-up, after finding two complete spokes in different settings."""
from itertools import permutations
from collections import Counter
import check as c

c.pool=False
forms=[tuple(map(c.code,ms)) for ms in c.spokes]
comparisons=[]
for sub in [59,60,61]:
    source=forms[sub-51]
    for (scan,segment),ms in c.segments.items():
        keys=tuple(map(c.code,ms))
        for i in range(len(ms)-len(source)+1):
            end=i+len(source)
            if keys[i:end]!=source:
                continue
            left=i==0 or ms[i-1]['word']!=ms[i]['word']
            right=end==len(ms) or ms[end-1]['word']!=ms[end]['word']
            comparisons.append([sub,scan,segment,int(left and right),int(not i and end==len(ms)),*c.detail(ms[i:end])])
c.save('elsewhere','segment scan other_segment bounded entire_segment ink box runs rotations',comparisons)

# Include each half on its own. Also try the reported last hook at 121061008
# both with and without the reader's alternative two lobes at 121061006.
full=[]
for kind,samples in c.samples.items():
    for folio,place,ms in samples:
        ks=tuple(map(c.code,ms))
        if kind=='bands':
            ks+=ks[:7]
        for j,q in enumerate(forms,51):
            cases=[('book',q)]
            if j in (56,61):
                cases.append(('hook',q[:-1]+('G63',)))
            if j==61:
                cases.append(('lobes_hook',q[:5]+('G64','G57','G63')))
            for case,target in cases:
                for i in range(len(ms)):
                    if ks[i:i+len(q)]==target:
                        match=(ms+ms)[i:i+len(q)]
                        full.append([j,case,kind,folio,place,*c.detail(match)])
c.save('complete','spoke case sample wheel position ink box runs rotations',full)
print('All full matches',full)

# Fix the two pictures and ask what the remaining eight contribute.
anchors={6:61,8:59} # Virgo, Scorpio
assert c.subjects[6]=='Virgo' and c.subjects[8]=='Scorpio'
others=[j for j in range(10) if j not in anchors]
alignment=[(54-51-(j-1))%12+51 for j in range(10)]
checks=[]
for kind in c.samples:
    scores={i:r for k,m,i,l,*r in c.matrix if m=='strict' and k==kind}
    def total(p):
        return sum(scores[alignment[j]][r] for j,r in zip(others,p))
    n=total(others)
    dist=Counter(map(total,permutations(others)))
    checks.append([kind,n,sum(v for x,v in dist.items() if x>=n),sum(dist.values()),
                   *[str(alignment[j])+'/'+str(scores[alignment[j]][j]) for j in others]])
print('Anchored',checks)
c.save('contrast','sample other_score at_least_observed orders '+' '.join(c.subjects[j] for j in others),checks)

# Compare complete labels regardless of placement or wheel order.
def distance(a,b):
    v=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        nextv=[i]
        for j,y in enumerate(b,1):
            nextv.append(min(v[j]+1,nextv[-1]+1,v[j-1]+int(x!=y)))
        v=nextv
    return v[-1]

right=(85,89,93,97,101,105,109,113,118,123,127,131)
paired=[]
near=[]
rwhole=[]
for side,ids in [('left',range(51,63)),('right',right)]:
    for position,seg in enumerate(ids,1):
        ms=c.segments[121,str(seg)]
        target=tuple(map(c.code,ms))
        assert None not in target
        matches=Counter()
        for f,place,cap in c.samples['figures']:
            k=distance(target,tuple(map(c.code,cap)))
            matches[k]+=1
            if k<=1:
                near.append([side,position,seg,k,f,place,*c.detail(cap)])
        paired.append([side,position,seg,len(ms),matches[0],matches[1],matches[2],sum(matches.values()),*c.detail(ms)])
        if side=='right':
            for f,place,band in c.samples['bands']:
                ks=tuple(map(c.code,band))
                for i in range(len(ks)):
                    if (ks+ks)[i:i+len(target)]==target:
                        rwhole.append([seg,position,f,place,*c.detail((band+band)[i:i+len(target)])])
c.save('captions','panel position segment length exact one_edit two_edits total ink box runs rotations',paired)
c.save('near','panel position segment edits wheel place ink box runs rotations',near)
c.save('right','segment position wheel place ink box runs rotations',rwhole)
print('right entries',rwhole)

# Preserve the original pixels used for the placement comparison at full scale.
import subprocess
for name,src,x,y,w,h in [('west','121_67r_1006194.tif',200,1260,950,1320),
                          ('upper','133_73r_1006206.tif',620,230,1440,820)]:
    subprocess.run(['vips','crop',c.A.parent/'images'/src,str(c.HERE/name)+'.jpg[Q=95]',
                    *map(str,[x,y,w,h])],check=True)
