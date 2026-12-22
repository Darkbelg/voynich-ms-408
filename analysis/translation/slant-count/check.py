"""Count runs with an arch. Check all longer slant sequences separately."""
from pathlib import Path
import sys, subprocess, hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reask'))
from echo import code,loc,ok,units,pages,small,Counter,rows,save,count,addr
from corpus import ROOT,HERE
D=HERE/'slant-count'
pp=pages()
hits=[];totals=[];longer=[];arches=Counter()
for mode in ('index','trial'):
    for s,ll in pp.items():
        for l in ll:
            if l[0].kind!='line':continue
            w=list(units([l],mode))
            for i,u in enumerate(w):
                if not ok(u) or len(u)!=2 or u[0].base!='G64' or u[1].base!='G13':continue
                prefix=i>0 and ok(w[i-1]) and code(w[i-1])==small
                hits.append(dict(mode=mode,n=count(code(u)),prefix=int(prefix),before=addr(w[i-1]) if i else '',**loc(u)))
    for n in range(5):
        cases=[r for r in hits if r['mode']==mode and r['n']==n]
        totals.append(dict(mode=mode,slants=n,whole=len(cases),same_opening=sum(r['prefix'] for r in cases)))
save(D/'counts.tsv',totals);save(D/'runs.tsv',hits)
assert [r['whole'] for r in totals]==[7,187,821,22,0,7,178,802,22,0]
assert [r['same_opening'] for r in totals]==[2,4,31,2,0]*2
for s,ll in pp.items():
    for l in ll:
        q=[(x,i) for i,m in enumerate(l) for x in ([p[0] for p in m.components] if m.components else [m.base])]
        b=[g for g,i in q]
        for i,k in enumerate(b):
            if k!='G8' or (i and b[i-1]=='G8'):continue
            j=i+1
            while j<len(b) and b[j]=='G8':j+=1
            direct=b[max(0,i-1):i]==['G64'] and b[j:j+1]==['G9']
            arch=b[max(0,i-2):i]==['G64','G57'] and b[j:j+1]==['G9']
            if arch:arches[j-i]+=1
            if j-i>=4 or direct:
                seg=l[q[max(i-1,0)][1]:q[min(j,len(q)-1)][1]+1]
                longer.append(dict(n=j-i,direct=int(direct),arch=int(arch),**loc(seg)))
save(D/'long.tsv',longer)
assert sum(r['n']==4 for r in longer)==13 and max(r['n'] for r in longer)==4
assert [r['scan'] for r in longer if r['n']==4 and r['direct']]==[10,37,45]
assert max(arches)==3
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
originals={int(x['order']):x for x in rows(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')}
photos=[]
for s,x,y,w,h in [(5,950,746,1195,386),(10,1580,1220,390,215),(33,940,1340,495,255),
                   (37,540,752,515,215),(45,680,480,463,235),(53,394,2513,589,316),(93,1040,790,680,204)]:
    r=originals[s];src=ROOT/r['file'];dest=D/('f'+r['yale_label']+'.png')
    assert digest(src)==r['sha256']
    subprocess.run(['vips','crop',str(src),str(dest)+'[strip]',str(x),str(y),str(w),str(h)],check=True)
    photos.append(dict(crop=dest.name,crop_sha256=digest(dest),x=x,y=y,w=w,h=h,**r))
save(D/'photos.tsv',photos)
print('Verified',len(hits),'run records over both divisions and',len(photos),'source images.')
