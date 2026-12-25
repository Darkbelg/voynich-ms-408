"""Reproduce the two directions and first-page tests."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'fourth/full'))
import find as f
c=f.c
held={int(r['ink']) for r in c.rows(c.VIS/'held.tsv')}
T=('G1','G87','G3')
A=T+('G75',)
B=T+('G296','G64','G75')
C=('G1','G87','G54')
H=T+('G13.1',)
outer={('G5','G296','G64','G75'):'marked',('G2','G296','G64','G75'):'bare'}
types={(A,):'curl',(B,):'cup and lobes',(A,C):'curl plus three',(B,C):'long pair',(H,):'one slant'}
def key(g):
    return tuple(m.strict if m.base=='G13' else m.base for m in g)
def good(z):
    return all(m.certain and m.ink not in held and m.seg==z[0][0].seg for g in z for m in g)
def info(gg):
    return dict(scan=gg[0][0].scan,row=gg[0][0].line,first=gg[1][0].ink,ink=' / '.join(c.addr(g) for g in gg),
                box=c.boxes(sum(gg,[])),firm=int(f.solid(gg)),reading=' / '.join(' '.join(c.seq(g)) for g in gg))
old={138041035,140005032,140031026,145019014,147013009,152005010,195006007}
scans={f.block[n//1000000] for n in old}
total=defaultdict(Counter)
catalog=[]; med=[];other=[]
for mode in ('index','trial'):
 for s,ll in f.book.items():
    for line in ll:
        if not line or line[0].kind!='line': continue
        gg=list(c.units([line],mode))
        for n in (1,2):
            for i in range(len(gg)-1-n):
                z=gg[i:i+n+2]
                if not good(z):continue
                l,*centre,r=map(key,z);choice=outer.get(l,'-'),outer.get(r,'-')
                opening=centre[0][:3]==T
                which=types.get(tuple(centre),'other opening' if not opening else 'other ending')
                marked=choice.count('-')
                area=('opposite' if choice[0]!=choice[1] else 'same') if not marked else 'no left' if marked==1 and choice[0]=='-' else 'no right' if marked==1 else 'neither'
                v=z[1][0].ink
                for tr in ['all']+(['outside'] if f.block[s] not in scans else [])+(['pools'] if 135<=s<=154 else []):
                    co=total[mode,tr,n,area]
                    co['windows']+=1
                    co['opening']+=int(opening)
                    co[which]+=1
                if not marked or which in ('curl','cup and lobes','curl plus three','long pair','one slant'):
                    q=dict(mode=mode,left=choice[0],right=choice[1],howmany=n,kind=which,opening=int(opening),discovery=int(v in old),outside=int(f.block[s] not in scans),**info(z))
                    if not marked:
                        catalog.append(q)
                        for j in range(len(gg)-1-n):
                            u=gg[j:j+n+2]
                            if not good(u) or j==i:continue
                            other.append(dict(case=v,mode=mode,n=n,at=j+1,overlap=int(abs(i-j)<n+2),target=int(key(u[1])[:3]==T),**info(u)))
                    if which not in ('other opening','other ending'):med.append(q)
c.save(d/'frames.tsv',catalog)
c.save(d/'middles.tsv',med)
c.save(d/'same-line.tsv',other)
c.save(d/'counts.tsv',[dict(mode=m,subset=tr,n=n,edges=k,**{u:q[u] for u in ['windows','opening',*types.values(),'other ending','other opening']})for (m,tr,n,k),q in sorted(total.items())])
print('all frames',len(catalog))
for q in catalog:
 if q['mode']=='index':print(q['left'],q['right'],q['first'],q['kind'],q['firm'])
# Same next-opening rule as the f1r study, any noninitial group, changing 0/1 initial signs and retaining at least two positions.
def cue(g,h):
    if not all(m.certain for m in g+h):return False
    a,b=c.seq(g),c.seq(h)
    return a!=b and any(len(a[i:])>=2 and a[i:]==b[j:] for i in (0,1) for j in (0,1))
hits=[]; shifts=[];windows=[]
for s,ll in f.book.items():
 lines={l[0].line:list(c.units([l])) for l in ll if l and not any(m.kind!='line' or m.seg>=900 for m in l)}
 pairs=set()
 for j in lines:
    targets=lines if s==3 else [j+1]
    for k in targets:
        if k not in lines or k==j:continue
        for g in lines[j][1:]:
            h=lines[k][0]
            if not cue(g,h):continue
            pairs.add((j,k))
            hits.append(dict(scan=s,row=j,next=k,delay=k-j,start=g[0].ink,opening=h[0].ink,
                previous=' '.join(c.seq(g)),following=' '.join(c.seq(h)),box=c.boxes(g),box2=c.boxes(h)))
 for j in lines:
    if not all(i in lines for i in range(j,j+8)):continue
    for direction in (1,-1) if s==3 else (1,):
        count=sum((k,k+direction) in pairs for k in range(j+(direction<0),j+8,2))
        windows.append(dict(scan=s,start=j,direction=direction,count=count))
 if s==3:
    for diff in range(-9,10):
        if not diff:continue
        src=[j for j in lines if j+diff in lines]
        shifts.append(dict(shift=diff,possible=len(src),hits=sum((j,j+diff) in pairs for j in src),sources=' '.join(str(j) for j in src if (j,j+diff) in pairs)))
c.save(d/'cues.tsv',hits)
c.save(d/'shifts.tsv',shifts)
c.save(d/'windows.tsv',windows)
print('f1r',[(r['row'],r['next'],r['previous'],r['following']) for r in hits if r['scan']==3 and r['delay']==1])
print('other pages',Counter(r['count'] for r in windows if r['scan']!=3))
