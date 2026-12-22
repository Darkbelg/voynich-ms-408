"""Edition 13. Predict one change in the six-site family with the other fixed."""
import sys
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby
from statistics import mean

OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import book, table, write, HERE
from evidence.hidden.predict import valid, box, gap
from evidence.hidden.sixaudit.count import key, label, isolated

DIGEST='55fb913b489712e6956bf0d9dd111ae6d41eb34f20a102d0d8e730153b3658dd'
SKIP={int(t['scan']) for t in table(HERE/'blindend/doubles.tsv')} | {147,154,162}
NAMES=('begin','end')
def cases():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:
        ps=book()
    else:
        from evidence.carry.previous import pages
        ps=pages('edition13')
    pool=[]
    for r in valid(ps):
        if r.s in SKIP: continue
        p=ps[r.s-1]
        for _,seg in groupby(r.sites,key=lambda a:a.seg):
            u=list(seg)
            w=tuple(map(key,u))
            d=[None]+[gap(a,b) for a,b in zip(u,u[1:])]+[None]
            for stop in range(4,len(u)):
                if d[stop]<15:continue
                for i in sorted(set(max((j for j in range(1,stop) if d[j]>=t),default=0) for t in (15,20))-{0}):
                    z=w[i:stop]
                    if len(z)<3:continue
                    if not all(z):continue
                    head=label(z[:2])
                    tail=label(z[-3:])
                    starts=head in ('G1 G87','G87 G54')
                    ends=tail in ('G296 G296 G75','G296 G64 G75')
                    if not (starts or ends):continue
                    family=int(ends and len(z)==6 and head in ('G1 G87','G87 G54') and label(z[2:3])=='G3')
                    g=d[i:stop+1]
                    if not (isolated(g,15) or isolated(g,20)):continue
                    def ctx(j):
                        if not 0<=j<len(w):return '-'
                        return label([w[j]]) if w[j] else '?'
                    left=[ctx(i-j) for j in range(1,8)]
                    right=[ctx(stop+j-1) for j in range(1,5)]
                    idx=r.sites.index(u[i])
                    pool.append(dict(scan=r.s,folio=p['label'],row=r.n,first=u[i].ink,last=u[stop-1].ink,
                        box=box(u[i:stop]),family=family,prefix=label(z[:-3]) if ends else None,suffix=label(z[2:]) if starts else None,
                        begin=int(head=='G87 G54') if starts else None,end=int('G64' in tail) if ends else None,
                        gaps=' '.join(map(str,g)),cut20=int(isolated(g)),cut15=int(isolated(g,15)),
                        offset=idx,length=len(r.sites),left=' '.join(left),right=' '.join(right),
                        local=str(HERE.parents[2]/p['source']),yale=p['yale']))
    return pool

def pairs(pool,name):
    by=defaultdict(list)
    other='prefix' if name=='end' else 'suffix'
    for a in pool:
        if a[other] is not None:by[a['scan'],a[other]].append(a)
    for (s,k),lst in by.items():
        for a in lst:
            if a[name]:
                for b in lst:
                    if not b[name] and a['row']!=b['row']:yield a,b

def leaf(s):
    # Shared recto/verso or related foldout views stay together.
    for l,h in [(121,132),(155,158),(161,166),(169,172),(177,182)]:
        if l<=s<=h:return l
    return s if s%2 else s-1

def contexts(a):
    t=(a['offset']+len(a['gaps'].split()[1:])/2)/a['length']
    groups=dict(position=[('third',int(t*3))],adjacent=[],far=[])
    for side in ['left','right']:
        for j,k in enumerate(a[side].split()[:4]):
            if k not in ('-','?'):
                groups['adjacent' if j==0 else 'far'].append((side,j,k))
    return groups

def agree(a,b):
    return sum(x==y and x not in ('-','?') for x,y in zip(a.split(),b.split()))

def match(a,b):
    return dict(same_third=int(contexts(a)['position']==contexts(b)['position']),
                same_left=agree(a['left'].split()[0],b['left'].split()[0]),
                same_right=agree(a['right'].split()[0],b['right'].split()[0]))

def cues(a,name):
    x,y=('G64','G296') if name=='end' else ('G54','G1')
    def balance(v):
        return v.count(x)-v.count(y)
    left=a['left'].split()
    return dict(middle=int(contexts(a)['position'][0][1]==1),
                echo_left=balance(left[1:4]),echo_right=balance(a['right'].split()[1:4]),
                distant=balance(left[4:7]),
                only_alt=left[1:4].count(x),only_base=-left[1:4].count(y))

def predict(pool,name,usedleaves):
    pp=list(pairs(pool,name))
    counts=Counter(a['scan'] for a,b in pp)
    x={a['first']:contexts(a) for a in pool}
    def delta(a,b):
        for v,sgn in [(a,1),(b,-1)]:
            for g,keys in x[v['first']].items():
                for k in keys:yield g,k,sgn
    # Mean paired differences on training scans, giving each scan one vote.
    weights=defaultdict(Counter)
    for s in counts:
        for a,b in pp:
            if leaf(a['scan'])!=leaf(s):
                for _,k,d in delta(a,b):
                    weights[s][k]+=d/counts[a['scan']]
    for a,b in pp:
        s=a['scan']
        z=Counter(dict(position=0,adjacent=0,far=0))
        for g,k,d in delta(a,b):
            z[g]+=d*weights[s][k]
        z['all']=sum(z.values())
        ca,cb=cues(a,name),cues(b,name)
        for k in ca:z[k]=ca[k]-cb[k]
        windows=[r['left'].split()[:4] for r in (a,b)]
        clean=int(all(all(k not in ('-','?') for k in w) and w[:3] not in
                      (['G75','G296','G296'],['G75','G64','G296']) for w in windows))
        newleaf=int(leaf(s) not in usedleaves)
        yield dict(clean=clean,newleaf=newleaf,target=name,scan=s,alt=a['first'],base=b['first'],**match(a,b),
                   **{g:int(round(m,8)>0)-int(round(m,8)<0) for g,m in z.items()})

def main():
    raw=cases()
    z=[a for a in raw if a['family']]
    used={a['scan'] for cut in (15,20) for name in NAMES for a,b in pairs([v for v in z if v['cut'+str(cut)]],name)}
    other=[a for a in raw if not a['family'] and a['scan'] not in used]
    ids={v['last'] for name in NAMES for a,b in pairs([v for v in other if v['cut20']],name) for v in (a,b)}
    other=[a for a in other if a['cut20'] and a['last'] in ids]
    assert len({a['first'] for a in z})==len(z)
    assert all(Path(a['local']).is_file() for a in z+other)
    assert not {a['scan'] for a in other}&(used|SKIP)
    if other:write(OUT/'transfer.tsv',other)
    write(OUT/'cases.tsv',z)
    tests=[]
    summary=[]
    for cut in [20,15,0]:
        pool=[a for a in z if a['cut'+str(cut)]] if cut else other
        for name in NAMES:
            pp=list(predict(pool,name,{leaf(s) for s in used|SKIP}))
            tests.extend(dict(cut=cut,**r) for r in pp)
            for match_on,cols in [('scan',[]),('clean',['clean']),('newleaf',['newleaf']),('third',['same_third']),('adjacent',['same_left','same_right']),('both',['same_third','same_left','same_right'])]:
                q=[r for r in pp if all(r[c] for c in cols)]
                for g in ['position','adjacent','far','all','middle','echo_left','echo_right','distant','only_alt','only_base']:
                    if g.startswith('only_') and match_on!='scan':continue
                    if not q or (match_on=='clean' and g!='echo_left') or (match_on=='newleaf' and g not in ('echo_left','middle')):continue
                    pages=defaultdict(list)
                    for r in q:pages[r['scan']].append(r[g])
                    c=Counter(r[g] for r in q)
                    summary.append(dict(cut=cut,target=name,match=match_on,model=g,n=len(q),pages=len(pages),
                        wins=c[1],ties=c[0],losses=c[-1],up=sum(sum(x)>0 for x in pages.values()),down=sum(sum(x)<0 for x in pages.values()),pair_rate=round((c[1]+.5*c[0])/len(q),4),
                        page_rate=round(.5+.5*mean(mean(a) for a in pages.values()),4)))
    write(OUT/'pairs.tsv',tests)
    write(OUT/'scores.tsv',summary)

if __name__=='__main__':main()
