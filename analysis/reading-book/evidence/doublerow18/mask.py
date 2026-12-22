"""Conceal the site following group three. No directions from the photographs."""
from .select import O,table,write,edition,rows,box,leaf,PARTS,full,gap,HELD
from collections import defaultdict, Counter
from itertools import groupby
from functools import lru_cache
FOCUS=(17013014,17016013,17024010)
def extract(mode,rr,ps):
    keys={int(t['last']):t for t in table(O/'scores.tsv') if t['mode']==mode and t['shift']=='0'}
    records=[]
    first=[]
    for s,lines in rr.items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        for r in lines:
            if r.bad or r.unsure or r.kind!='line' or r.n in p.get('detachedRows',[]):continue
            for _,g in groupby(r.sites,key=lambda a:a.seg):
                u=list(g)
                w=[full(a) if a.codes else None for a in u]
                if len(u)>=3 and all(w[1:3]):first.append(dict(scan=s,row=r.n,ink=u[0].ink,form=w[0],right=' '.join(w[1:3]),box=box(u[:3])))
                for i in range(2,len(u)-2):
                    v=w[i-2:i]+w[i+1:i+3]
                    if not all(v):continue
                    a=u[i]
                    d=gap(u[i-1],a)
                    ref=keys.get(u[i-1].ink)
                    cut=p['evidence'][u[i-1].idx][0]=='space' if mode=='book' else d>=15
                    if ref:assert cut
                    records.append(dict(scan=s,leaf=leaf(s),ink=a.ink,row=r.n,case=ref['case'] if ref else '-',form=w[i] or '?',
                         division=int(cut),before=d,after=gap(a,u[i+1]),left=' '.join(v[:2]),right=' '.join(v[2:]),box=box([a]),context=box(u[i-2:i+3])))
    return records,first
def feats(t):
    a,b=t['left'].split()
    c,d=t['right'].split()
    return ((1,b),(2,c),(3,b,c),(4,a,b,c),(5,b,c,d),(6,a,b,c,d))
def scope(t):
    yield 'all'
    yield 'cut' if t['division'] else 'inside'
    if t['case']!='-':
        yield 'fourth'
        yield t['case']
def score(mode,records):
    pool=defaultdict(Counter)
    remove=defaultdict(Counter)
    tests=[t for t in records if t['case']!='-' or t['ink'] in FOCUS]
    supports=set(k for t in tests for k in feats(t))
    refs={t['ink']:t for t in tests if t['ink'] in FOCUS}
    parallels=[]
    dims=defaultdict(Counter)
    def size(t):
        x,y,X,Y=map(int,t['box'].split())
        return X-x,Y-y
    for t in records:
        if t['form']=='?':continue
        keys=feats(t)
        if mode=='book':
            for ink,r in refs.items():
                k=feats(r)
                if keys[2]==k[2] or (t['scan']==17 and (t['left']==r['left'] or t['right']==r['right'])):
                    parallels.append(dict(target=ink,shared=sum(a==b for a,b in zip(k,keys)),**t))
        if t['leaf'] in HELD:continue
        dims[size(t)][t['form'],t['leaf']]+=1
        for key in ['base']+[(a,k) for k in keys if k in supports for a in scope(t)]:
            pool[key][t['form']]+=1
            remove[t['leaf'],key][t['form']]+=1
    if mode=='book':write(O/'parallels.tsv',parallels)
    @lru_cache(maxsize=5000)
    def kernel(w,h):
        a,b=Counter(),defaultdict(Counter)
        for i in range(w-10,w+11):
            for j in range(h-10,h+11):
                for (f,l),n in dims.get((i,j),{}).items():
                    a[f]+=n
                    b[l][f]+=n
        return a,b
    predictions=[]
    for t in tests:
        def count(k):return pool[k]-remove[t['leaf'],k]
        base=count('base')
        ans=t['form']
        vocab=sorted(base)
        n=base.total()
        freq=[base[v]/n for v in vocab]
        d,l=kernel(*size(t))
        counts=d-l[t['leaf']]
        den=counts.total()+10
        geo=[(counts.get(v,0)+10*p)/den for v,p in zip(vocab,freq)]
        def refine(k,prev):
            z=count(k)
            tot=z.total()+10
            return [(z.get(v,0)+10*p)/tot for v,p in zip(vocab,prev)]
        def avg(a,b):return [(x+y)/2 for x,y in zip(a,b)]
        def update(k):
            a,b,c,d,e,f=feats(t)
            q=refine((k,c),avg(refine((k,a),freq),refine((k,b),freq)))
            return refine((k,f),avg(refine((k,d),q),refine((k,e),q)))
        def target(k,prior):
            return refine((k,feats(t)[-1]),prior)
        allsites=update('all')
        restricted=target('cut',allsites)
        fourth=target('fourth',restricted)
        scores=dict(local=allsites,cut=restricted,fourth=fourth,inside=target('inside',allsites),same=target(t['case'],fourth))
        joint=[a*b/c for a,b,c in zip(geo,allsites,freq)]
        denom=sum(joint)
        scores['size']=geo
        scores['joint']=[x/denom for x in joint]
        out=dict(mode=mode,split='reserve' if t['leaf'] in HELD else 'other',**t)
        for k,z in scores.items():
            top=max(z)
            w=[a for a,v in zip(vocab,z) if top-v<1e-12]
            out[k+'guess']=' '.join(w)
            out[k]=int(ans in w)/len(w) if ans!='?' else ''
            out[k+'top']=' '.join('%s=%.5f'%(vocab[i],z[i]) for i in sorted(range(len(z)),key=lambda i:-z[i])[:4]) if t['ink'] in FOCUS else ''
        for k in ('all','cut','fourth','inside',t['case']):
            out['n'+('same' if k==t['case'] else k)]=count((k,feats(t)[-1])).total()
        predictions.append(out)
    return predictions
def run():
    ps=edition()
    rr=rows(ps)
    out=[]
    for mode in ('book','px'):
        data,first=extract(mode,rr,ps)
        out+=score(mode,data)
    write(O/'forecasts.tsv',out)
    first_match=next(t for t in first if t['ink']==17013001)
    matches=[t for t in first if t['right']==first_match['right'] and t['form'] and leaf(t['scan']) not in HELD|{17}]
    if matches:write(O/'initial.tsv',matches)
    print(first_match,Counter(t['form'] for t in matches))
    f=[t for t in out if t['mode']=='book' and t['ink'] in FOCUS]
    assert len(f)==3
    write(O/'f8r.tsv',f)
    for t in f:print(t['ink'],t['localtop'],t['cuttop'],t['insidetop'],t['sametop'],t['nall'],t['ncut'],t['ninside'],t['nfourth'])
    z=[]
    for mode in ('book','px'):
        for split in ('reserve','other'):
            for case in ('all','start','turn','resume'):
                q=[t for t in out if t['mode']==mode and t['split']==split and t['form']!='?' and (case=='all' or t['case']==case)]
                if not q:continue
                z.append(dict(mode=mode,panel=split,case=case,n=len(q),matched=sum(t['nall']>0 for t in q),repeat=sum(t['nfourth']>0 for t in q),**{k:round(sum(t[k] for t in q),4) for k in ('local','cut','fourth','same','inside','size','joint')}))
    write(O/'forecasts-summary.tsv',z)
if __name__=='__main__':run()
