from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from itertools import groupby,islice
import sys
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import rows,table,book,HERE,PARTS,write
from evidence.carry.previous import pages
SHA='bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d'
ps=book() if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA else pages('edition18')
rs=rows(ps)
src={int(t['scan']):t for t in table(HERE/'fresh18/scans.tsv')}
def ids(a):return ' '.join(map(str,a))
def sig(a):return '+'.join(m[2] or m[1] for m in a.ms) if a.codes else ''
def dim(a):
    x,y,u,v=a.box
    return (u-x,v-y)
def old(t,keys):return any(int(t[k]) for k in keys.split())
facts={int(t['ink']):t for t in table(HERE/'fresh18/sites.tsv')}
seen={(int(t['scan']),int(t['row'])) for t in table(HERE/'fresh18/rows.tsv') if old(t,'narrative adjacent crop packet review direct buffer')}
extra=set()
assert sha256(b"".join((HERE/"review.tsv").read_bytes().splitlines(keepends=True)[:572])).hexdigest()=="8cdbe19329d231e5235f25366f641e83f6d7f64f9d69cb898a67efe284ce119c"
for name in ['restart18/observations','doublerow18/observations','review']:
    for t in islice(table(HERE/(name+'.tsv')),571 if name=='review' else None):
        s=int(t['scan'])
        n=int(t['row'])
        seen.update((s,j) for j in range(n-1,n+2))
        extra.add(int(t['ink']))
mask={int(i) for name in ['restart18/questions','close18/book-trials','close18/px-trials','join18/book-sites','join18/10-sites','join18/15-sites','join18/20-sites'] for t in table(HERE/(name+'.tsv')) for i in t['inks'].split()}
mask.update(int(t['ink']) for t in table(HERE/'doublerow18/forecasts.tsv'))
def tier(a):
    f=facts[a.ink]
    if old(f,'packet review direct buffer') or a.ink in extra:return 3
    if int(f['mask']) or a.ink in mask:return 2
    if (a.s,a.r) in seen:return 1
    return 0
labels=defaultdict(list)
tr=defaultdict(list)
examples=[]; raw=defaultdict(list); boxes=defaultdict(list)
banned={(int(t['scan']),int(t['row'])) for t in table(HERE/'blindend/doubles.tsv')}
def frames(a):
    L,R=a.ctx
    for i in range(1,len(L)+1):
        for j in range(1,len(R)+1):
            yield L[:i],R[:j]
for s,rr in rs.items():
    if not 3<=s<=206:continue
    for r in rr:
        for a in r.sites:
            a.s=s;a.r=r.n;a.leaf=int(src[s]['leaf']);a.val=sig(a)
            a.cut=ps[s-1]['evidence'][a.idx][0]!='none'
        if r.kind=='label' and all(a.val for a in r.sites):
            labels[tuple(a.val for a in r.sites)].append(r.sites[0])
        if r.kind!='line' or r.unsure or r.bad or s in PARTS|{129,130} or r.n in ps[s-1].get('detachedRows',[]) or (s,r.n) in banned:continue
        for _,seg in groupby(r.sites,key=lambda a:a.seg):
            u=list(seg)
            for i,a in enumerate(u[1:-1],1):
                l=[];q=[]
                for b in u[max(0,i-3):i][::-1]:
                    if not b.val:break
                    l.append((b.val,b.cut))
                for j,b in enumerate(u[i+1:i+4],i):
                    if not b.val:break
                    q.append((b.val,u[j].cut))
                if not l or not q:continue
                a.ctx=tuple(l),tuple(q)
                a.left=u[i-1];a.right=u[i+1]
                a.segdata=(u,i)
                if len(a.ms)==1 and a.val:
                    boxes[dim(a)].append(a)
                    for L,R in frames(a):raw[tuple(x[0] for x in L),tuple(x[0] for x in R)].append(a)
                if not (u[i-1].cut or a.cut):continue
                start=i
                while start and not u[start-1].cut:start-=1
                end=i
                while end<len(u)-1 and not u[end].cut:end+=1
                a.w=(tuple(x.val for x in u[start:i]),tuple(x.val for x in u[i+1:end+1]))
                if len(a.ms)!=1 or not (a.val or a.ms[0][1]=='?'):continue
                examples.append(a)
                if a.val:
                    for k in frames(a):tr[k].append(a)
def votes(a,k):
    pool=[b for b in tr.get(k,[]) if b.leaf!=a.leaf]
    c=Counter(b.val for b in pool)
    if not pool:return
    g,n=c.most_common(1)[0]
    return (g,n,len(pool),c,pool)
def rank(a):
    choices=[]
    for k in frames(a):
        l,r=map(len,k)
        if l+r<=2:continue
        res=votes(a,k)
        if not res:continue
        g,n,t,c,p=res
        choices.append(((t>=5,max(l,r)==3,l+r,t),k,res))
    if not choices:return
    _,k,(g,n,t,c,p)=max(choices,key=lambda x:x[0])
    l,r=map(len,k)
    def sub(i,j):
        return votes(a,(k[0][:i],k[1][:j]))[0]
    hits=[b for b in labels.get(a.w[0]+(g,)+a.w[1],[]) if b.leaf!=a.leaf]
    b=min((b for b in p if b.val==g),key=lambda b:sum(abs(x-y) for x,y in zip(dim(a),dim(b))))
    return dict(tier=tier(a),ink=a.ink,scan=a.s,row=a.r,box=ids(a.box),dim=ids(dim(a)),left=l,right=r,
        guess=g,n=n,total=t,smooth=round(n/(t+3),4),short=sub(1,1),two=sub(2,2),near=sub(1 if k[0][0][1] else l,1 if k[1][0][1] else r),
        ref=b.ink,refscan=b.s,refbox=ids(b.box),refdim=ids(dim(b)),label=hits[0].ink if hits else '',others=ids(f'{z}:{m}' for z,m in c.most_common(6)),frame=str(k))
def holes():
    u=[rank(a) for a in examples if not a.val]
    v=sorted(filter(None,u),key=lambda t:(t['tier']>1,max(t['left'],t['right'])<3,-t['smooth'],t['tier']))
    print(len(u),len(v))
    write(OUT/'holes.tsv',v)
if __name__=='__main__':holes()
