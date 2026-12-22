"""python3 -B analysis/shelf-study/order/order.py [--release]"""
import sys, random, itertools
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent))
from corpus import *
from labels import assigned, center

def xy(r):
    return center(bbox(r.m))

def bands(rows):
    vessels={(x['scan'],x['row']) for x in assigned(rows) if x['assigned']=='vessel'}
    out=[]
    for scan in sorted({r.s for r in rows if r.d=='ingredient'}):
        subset=[r for r in rows if r.s==scan]
        left=sorted(bbox(r.m)[0] for r in subset if r.k=='line')
        edges=[b-150 for a,b in zip(left,left[1:]) if b-a>1500]
        panels=defaultdict(list)
        for r in subset:
            if (r.s,r.n) in vessels and r.k=='label': continue
            x=xy(r)[0] if r.k=='label' else bbox(r.m)[0]
            r.panel=(scan,sum(x>=e for e in edges))
            if r.k=='label': panels[r.panel].append(r)
        for panel,labels in sorted(panels.items()):
            band=[]
            for r in sorted(labels,key=lambda r:xy(r)[1]):
                if band and xy(r)[1]>xy(band[0])[1]+300:
                    out.append(sorted(band,key=xy))
                    band=[]
                band.append(r)
            if band:out.append(sorted(band,key=xy))
    return out

def destinations(rows):
    prev={}
    iblocks=Counter()
    stars=Counter()
    for r in rows:
        if r.k!='line' or r.d not in ('ingredient','herbal','stars'): continue
        if r.d=='ingredient':
            if abs(prev.get(r.panel,-1000)-xy(r)[1])>200: iblocks[r.panel]+=1
            prev[r.panel]=xy(r)[1]
            r.block=(r.panel,iblocks[r.panel])
        if r.d=='herbal': r.block=(0,r.s)
        if r.d=='stars':
            stars[r.s]+=int(r.star)
            if not stars[r.s]:continue
            r.block=(r.s,stars[r.s])
        yield r

def secure(r):
    return tuple(v if v!='?' and not m[4] else '?' for m,v in zip(r.m,r.base))

def masks(t,unknown=False):
    for i,x in enumerate(t):
        if not unknown or x=='?':yield (i,t[:i]+t[i+1:])

def eligible(r,rescue):
    n=len(r.m)
    return 3<=n<=12 and r.q.count('?')<=int(rescue and n>=4)

def find_hits(bs,dest):
    index=defaultdict(list)
    lengths=set()
    for r in itertools.chain.from_iterable(bs):
        r.hits=defaultdict(list)
        r.q=secure(r)
        if eligible(r,True):
            lengths.add(len(r.q))
            for key in masks(r.q,'?' in r.q):index[key].append(r)
    for d in dest:
        t=secure(d)
        for n in sorted(lengths):
            for j in range(len(t)-n+1):
                k=j+n
                u=t[j:k]
                uncertain=u.count('?')
                if uncertain>int(n>=4):continue
                for pos,rest in masks(u,uncertain):
                    for r in index.get((pos,rest),()):
                        if d.d=='ingredient' and d.panel!=r.panel:continue
                        if '?' in r.q or uncertain:
                            if n<4:continue
                            methods=['rescue']
                        elif u!=r.q:
                            if n<4:continue
                            methods=['changed']
                        else:
                            if pos: continue
                            methods=['base','rescue','changed']
                            if d.strict[j:k]==r.strict: methods.append('strict')
                            if (j,k) in d.groups: methods.append('group')
                            if (j,k) in d.trial: methods.append('trial')
                        for method in methods:r.hits[method,d.d].append((d,j,k))

targets={'near':('ingredient',0),'herbal':('herbal',1),'stars':('stars',1),
         'one_herbal':('herbal',0),'one_star':('stars',0)}
def witness(seq,mode,target):
    domain,step=targets[target]
    hits=[r.hits[mode,domain] for r in seq]
    if not all(hits):return None
    for hit in hits[0]:
        path=[hit]
        for others in hits[1:]:
            prev,_,end=path[-1]
            key=(prev.block[0],prev.block[1]+step)
            found=next((x for x in others if x[0].block==key and
                        (step or (x[0].n,x[1])>=(prev.n,end))),None)
            if not found:break
            path.append(found)
        if len(path)==len(seq): return path
    return None

def address(r,j,k):
    loc=r.at(j,k)
    return f"{r.id}@{j}+{k-j}#{loc['first']}.{loc['part']}-{loc['last']}.{loc['lastpart']}[{loc['box']}]"
def fixture(bs):
    for i,b in enumerate(bs):
        for j,r in enumerate(b):
            yield dict(band=i+1,slot=j+1,location=address(r,0,len(r.m)),
                secure=int(eligible(r,False)),rescue=int(eligible(r,True)),length=len(r.m))

N=9999
def score(bs,mode,n,examples):
    rng=random.Random(408)
    keys=['pooled',*targets]
    hits_bands=Counter()
    elig=0
    sums=[0]*(N+2)
    for bnum,band in enumerate(bs,1):
        ids=[i for i,r in enumerate(band) if eligible(r,mode=='rescue')]
        windows=[tuple(range(i,i+n)) for i in range(len(band)-n+1)
                 if all(x in ids for x in range(i,i+n))]
        if not windows:continue
        obs=set(windows)
        flags={}
        has=set()
        for perm in itertools.permutations(ids,n):
            seq=[band[x] for x in perm]
            if len(set(r.q for r in seq))<n:continue
            if perm in obs:elig+=1
            supports={}
            for target in targets:
                path=witness(seq,mode,target)
                if not path:continue
                supports[target]=path
                if perm in obs:
                    examples.append(dict(method=mode,n=n,target=target,band=bnum,
                            labels=' '.join(address(r,0,len(r.m)) for r in seq),
                            destinations=' '.join(address(*x) for x in path)))
            if any(k in supports for k in ('near','herbal','stars')):supports['pooled']=1
            if supports:
                flags[perm]=sum(1<<(16*keys.index(k)) for k in supports)
                if perm in obs:has.update(supports)
        hits_bands.update(has)
        if not flags:continue
        slots=list(range(len(band)))
        rev=slots.copy()
        for i,j in zip(ids,reversed(ids)):rev[i]=j
        def total(order):
            return sum(flags.get(tuple(order[i] for i in win),0) for win in windows)
        sums[0]+=total(slots)
        sums[1]+=total(rev)
        for trial in range(2,N+2):
            rng.shuffle(ids)
            for i,j in zip(sorted(ids),ids):slots[i]=j
            sums[trial]+=total(slots)
    for i,k in enumerate(keys):
        actual,reverse,*null=[(v>>(16*i))&65535 for v in sums]
        yield dict(method=mode,n=n,target=k,windows=elig,matched=actual,bands=hits_bands[k],
            reversed=reverse,null_mean=round(sum(null)/N,4),null95=sorted(null)[int(.95*N)],
            p=(1+sum(x>=actual for x in null))/(N+1))

def run(name,bs,dest,methods):
    print(name,len(bs),len(dest),flush=True)
    find_hits(bs,dest)
    table(OUT/(name+'-labels.tsv'),fixture(bs))
    examples=[]
    stats=[]
    for mode in methods:
        for n in (2,3): stats.extend(score(bs,mode,n,examples))
    table(OUT/(name+'-stats.tsv'),stats)
    table(OUT/(name+'-hits.tsv'),examples,['method','n','target','band','labels','destinations'])
    counts=[]
    for mode in methods:
        for domain in ('ingredient','herbal','stars'):
            labels=[r for b in bs for r in b if eligible(r,mode=='rescue')]
            counts.append(dict(method=mode,domain=domain,eligible=len(labels),
                repeated=sum(bool(r.hits[mode,domain]) for r in labels),
                occurrences=sum(len(r.hits[mode,domain]) for r in labels)))
    table(OUT/(name+'-single.tsv'),counts)
    print(stats[0],len(examples),flush=True)

if __name__=='__main__':
    release=sys.argv[1:]==['--release']
    rr=load(release)
    bs=bands(rr)
    dest=list(destinations(rr))
    fit=[b for b in bs if b[0].s not in HOLD]
    methods=['base','strict','group','trial','changed','rescue']
    if release:
        run('new',[b for b in bs if b[0].s in HOLD],dest,methods)
        run('transfer',fit,[r for r in dest if r.s in HOLD and r.d!='ingredient'],methods)
    else:
        run('fit',fit,dest,methods)
