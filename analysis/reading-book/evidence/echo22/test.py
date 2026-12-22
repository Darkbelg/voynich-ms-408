"""Edition 21. Count maximal starts and test what follows on one uninterrupted line."""
from collections import Counter
from hashlib import sha256
from itertools import groupby, pairwise
from ..model import book, rows, write, HERE, PARTS
from ..twosides19.base import full, gap, box, leaf

OUT = HERE/'echo22'
SHA = '0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84'
T = (1,87,3,296,296,64,75)

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:
        return book()
    from ..carry.previous import pages
    return pages('edition21')

def segments():
    ps=edition()
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130}:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            for _,seg in groupby(r.sites,key=lambda a:a.seg):
                u=list(seg)
                w=tuple(a.first if len(a.codes)==1 else full(a) if a.codes else None for a in u)
                yield p,r,u,w

def prefix(w,a):
    for x,y in zip(w,a):
        if not x:return None
        if x!=y:return 0
    return 1 if len(w)>=len(a) else None

FAMILY=[(1,)*h+(87,3)+(296,)*n+(64,75) for h in (0,1) for n in (1,2)]
def family(w):
    # G1 belongs to the next sequence when present. Exclude ambiguous starts below.
    return next((a for a in FAMILY if prefix(w,a)),())

def cases():
    out=[]
    for p,r,u,w in segments():
        start={}
        for i,k in enumerate(w):
            if k not in (1,87) or k==87 and i and w[i-1] in (1,None):continue
            a=family(w[i:])
            if not a:continue
            j=i+len(a)
            start[j]=(i,a)
            v=u[i:j]
            y=w[j:]
            z=u[j:j+7]
            q=i
            age=1
            while q in start and start[q][1]==a:
                age+=1
                q=start[q][0]
            prev=start.get(i,(-1,()))[1]
            head=a[:a.index(3)+1]
            t=dict(scan=r.s,leaf=leaf(r.s),folio=p['label'],row=r.n,
                   start=v[0].ink,end=v[-1].ink,box=box(v),G1=int(a[0]==1),cups=a.count(296),
                   tip=full(v[len(head)-1]),age=age,first=u[q].ink,
                   before=full(u[i-1]) if i and w[i-1] else '?' if i else '',
                   prior='same' if prev==a else 'other' if prev else 'none',
                   priorTip=full(u[i-1-prev.count(296)-2]) if prev else '',
                   gapBefore=gap(u[i-1],v[0]) if i else '',
                   inside=' '.join(str(gap(x,b)) for x,b in pairwise(v)),
                   gapAfter=gap(v[-1],z[0]) if z else '',
                   remaining=len(y),nextStart=z[0].ink if z else '',nextBox=box(z) if z else '',
                   nextSites=' '.join(full(x) if x.codes else '?' for x in z),
                   nextG1=prefix(y,(1,)),restart=prefix(y,head),repeat=prefix(y,a),
                   exactTip=prefix(y,a) and int(full(v[len(head)-1])==full(z[len(head)-1])),
                   related=1 if family(y) else None if any(prefix(y,b) is None for b in FAMILY) else 0,
                   room=int(len(y)>=7 and all(y[:7])),
                   local=str(HERE.parents[2]/p['source']),yale=p['yale'])
            out.append(t)
    return out

def chains():
    """Detect successive openings without using pockets or spaces."""
    records=[]
    for p,r,u,w in segments():
        runs=[]
        for i in range(len(u)-1):
            if w[i:i+2]!=(87,3) or i and w[i-1] is None:continue
            j=i-int(i>0 and w[i-1]==1)
            if not runs or not (3<=j-runs[-1][-1][1]<=6 and all(w[runs[-1][-1][1]:j])):
                runs.append([])
            runs[-1].append((j,i))
        for run in runs:
            if len(run)<2:continue
            for n,(j,i) in enumerate(run,1):
                k=run[n][0] if n<len(run) else len(u)
                a=u[j:k]
                edge=n==len(run)
                final=edge and 3<=k-i<=6 and all(w[j:k]) and u[-1]==r.sites[-1]
                records.append(dict(scan=r.s,folio=p['label'],row=r.n,leaf=leaf(r.s),
                    chain=u[run[0][0]].ink,length=len(run),position=n,start=a[0].ink,
                    lastOpening=int(edge),lineEnd=int(final),G1=i-j,tip=full(u[i+1]),
                    end=a[-1].ink if not edge or final else '',box=box(a if not edge or final else u[j:i+2]),
                    forms=' '.join(full(x) for x in (a if not edge or final else u[j:i+2])),
                    pocket=int(w[k-1]==75) if not edge or final else '',
                    gap=gap(a[-1],u[k]) if not edge else '',
                    biggestInside=max(gap(x,y) for x,y in pairwise(a)) if not edge or final else '',
                    local=str(HERE.parents[2]/p['source']),yale=p['yale']))
    return records

def match(data):
    out=[]
    for g,n in [(1,2),(1,1),(0,2),(0,1)]:
        subset=[z for z in data if z['G1']==g and z['cups']==n]
        for metric in ('restart','repeat','related'):
            first=[z for z in subset if z['age']==1 and z[metric] is not None]
            second=[z for z in subset if z['age']==2 and z[metric] is not None]
            for mode in ('all','tip','room','previous pocket','omit 77 and 108'):
                for t in second:
                    if mode=='omit 77 and 108' and t['leaf'] in (139,193):continue
                    other=[z for z in first if z['scan']==t['scan'] and z['row']!=t['row']]
                    if mode=='tip':other=[z for z in other if z['tip']==t['tip']]
                    if mode=='room':other=[z for z in other if z['room'] and t['room']]
                    if mode=='previous pocket':other=[z for z in other if z['before']=='G75']
                    if not other:continue
                    train=[z[metric] for z in second if z['leaf']!=t['leaf']]
                    out.append(dict(G1=g,cups=n,metric=metric,mode=mode,first=t['first'],
                        second=t['start'],leaf=t['leaf'],observed=t[metric],
                        expected=sum(z[metric] for z in other)/len(other),
                        controls=' '.join(str(z['start']) for z in other),
                        trainHits=sum(train),trainN=len(train),
                        predict=int(sum(train)*2>len(train)) if train else ''))
    write(OUT/'matched.tsv',out)
    scores=[]
    def label(t):return t['G1'],t['cups'],t['metric'],t['mode']
    for (g,n,k,m),group in groupby(out,key=label):
        a=list(group)
        scores.append(dict(G1=g,cups=n,metric=k,mode=m,matched=len(a),
                           observed=sum(t['observed'] for t in a),
                           expected=round(sum(t['expected'] for t in a),3),
                           heldLeafCorrect=sum(t['observed']==t['predict'] for t in a) if m=='all' else ''))
    write(OUT/'scores.tsv',scores)

def run():
    data=cases()
    assert FAMILY[-1]==T
    seven=[z for z in data if z["G1"] and z["cups"]==2 and z["age"]==2]
    assert len(seven)==22 and sum(t["restart"] or 0 for t in seven)==12
    assert [t["first"] for t in seven if t["repeat"]]==[193048030,194040008]
    write(OUT/'copies.tsv',data)
    match(data)
    seq=chains()
    for _,it in groupby(seq,key=lambda z:z['chain']):
        prev=0
        for t in it:
            t['precedingPockets']=prev
            prev=prev+1 if t['pocket'] else 0
    write(OUT/'chains.tsv',seq)
    assert [z['chain'] for z in seq if z['length']>=8 and z['position']==1]==[193031010,194040008]
    for k in range(4):
        print('At least',k,'prior pockets outside f108',
              Counter((z['lineEnd'],z['pocket']) for z in seq if z['leaf']!=193 and
                      z['precedingPockets']>=k and z['pocket']!=''))
    a=[t for t in seq if t['leaf']!=193 and not t['lastOpening'] and t['pocket']]
    print('Widest at pocket',sum(t['gap']>t['biggestInside'] for t in a),len(a))

if __name__=='__main__':run()
