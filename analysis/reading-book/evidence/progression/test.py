from .prepare import *
from itertools import product

def extract(ps):
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        lead=None
        buf=[]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):
                lead=None
                buf=[]
                continue
            if lead and (buf or [lead])[-1].next is not r:lead=None;buf=[]
            if lead:buf.append(r)
            if p['evidence'][r.sites[-1].idx][0]!='stop':continue
            if buf:
                for j,q in enumerate(buf):
                    side='single' if len(buf)==1 else 'first' if not j else 'last' if j==len(buf)-1 else 'middle'
                    yield q,dict(scan=s,folio=p['label'],row=q.n,start=lead.n+1,end=r.n,
                        location=side,left=lead.sites[-1].reason,right=r.sites[-1].reason,sites=len(q.sites),
                        width=max(t.box[2] for t in q.sites)-min(t.box[0] for t in q.sites),
                        sample='reserve' if s in RESERVE else 'dev')
            lead=r
            buf=[]

def spots(r,meta,w):
    for _,g in groupby(r.sites,key=lambda a:a.seg):
        u=list(g)
        d=[None]+[gap(a,b) for a,b in zip(u,u[1:])]
        for j in range(2,len(u)-1):
            if not (u[j].codes==(75,) and u[j-1].codes in [(296,),(64,)] and u[j-2].codes and u[j+1].codes):continue
            if d[j]>=w or not w<=d[j+1]<=150:continue
            trim=min(r.sites.index(u[j])-1,len(r.sites)-r.sites.index(u[j])-1)
            k=j-1
            while k and d[k]<w:k-=1
            stem=' '.join(full(a) for a in u[k:j-1]) if k and d[k]<=150 and all(a.codes for a in u[k:j-1]) else None
            triple=j>=3 and u[j-2].codes==(296,) and d[j-1]<w and bool(u[j-3].codes)
            six=(stem is not None and r.s not in (147,148,153,154) and triple and k==j-5 and k>0 and d[k]<=150 and
                [full(a) for a in u[k:j-1]] in [['G1','G87','G3','G296'],['G87','G54','G3','G296']])
            yield dict(meta,ink=u[j-1].ink,pocket=u[j].ink,loop=int(u[j-1].first==64),
                box=box(u[j-1:j+1]),after=d[j+1],before=d[j-1],inside=d[j],trim=trim,
                triple=int(triple),six=int(six),stem=stem,previous=' '.join(full(a) for a in u[j-3:j-1]) if j>=3 and u[j-3].codes else None,
                following=full(u[j+1]),first=u[k].ink)

def score(lines,main,w,kind,trim):
    qualified=[t for t in main if (kind=='pair' or t[kind]) and t['trim']>=trim]
    ref=defaultdict(list)
    for t in qualified:ref[t['scan'],t['row']].append(t)
    turns=[]
    contrast=[]
    for a in lines:
        s,n,end,start=a['scan'],a['row'],a['end'],a['start']
        if a['location']=='single':continue
        tail=ref[s,n]
        if not tail:continue
        for cmp,pos in [('entry',end),('restart' if n==end else 'ordinary',n+1)]:
            if cmp=='entry' and n!=start:continue
            other=ref[s,pos]
            if not other or other[0]['location']=='single':continue
            o=other[0]
            v=mean(t['loop'] for t in other)-mean(t['loop'] for t in tail)
            key=dict(sample=a['sample'],scan=s,row=n,next=pos,mark=a['right'],here=len(tail),there=len(other),
                width=a['width'],nextwidth=o['width'],score=v,sites=a['sites'],nextsites=o['sites'],
                prior=' '.join(str(t['ink']) for t in tail),later=' '.join(str(t['ink']) for t in other))
            if cmp!='entry':turns.append(dict(key,test=cmp))
            if cmp=='ordinary':
                if end-start<2:continue
                cmp='early' if n==start else 'late' if n+1==end else 'middle'
            contrast.append(dict(key,test=cmp))
    for sample in ['dev','reserve','all']:
        choose=lambda t:sample=='all' or t['sample']==sample
        for name in ['entry','early','middle','late','restart']:
            g=[t for t in contrast if t['test']==name and choose(t)]
            yield 'summary',stats(w,kind,trim,sample,name,g)
        for tier in ['previous','stem']:
            for unit in ['entry','page']:
                by=defaultdict(lambda:defaultdict(list))
                for t in qualified:
                    if not choose(t) or t[tier]==None or t['location'] not in ('first','last'):continue
                    by[t['scan'],t['start'] if unit=='entry' else 0,t[tier],t['following']][t['location']].append(t)
                z=[]
                for b in by.values():
                    for x,y in product(b['first'],b['last']):
                        z.append(dict(scan=x['scan'],score=y['loop']-x['loop'],first=x['ink'],last=y['ink'],tier=tier,unit=unit,kind=kind))
                yield 'summary',stats(w,kind,trim,sample,unit+'_'+tier,z)
                if w==15 and not trim and sample=='all':
                    for t in z:yield 'matches',t
        for stars in [0,1]:
            for limit in [0,1]:
                g=[]
                for a in turns:
                    if not choose(a) or a['test']!='restart' or (stars and a['mark']!='star'):continue
                    for b in turns:
                        if b['test']!='ordinary' or b['scan']!=a['scan'] or not 1<abs(b['row']-a['row'])<=12:continue
                        if (b['here'],b['there'])!=(a['here'],a['there']):continue
                        if limit and any(abs(a[k]-b[k])>d for k,d in [('width',150),('nextwidth',150),('sites',5),('nextsites',5)]):continue
                        g.append(dict(scan=a['scan'],score=(a['score']-b['score']>1e-12)-(b['score']-a['score']>1e-12),restart=a['row'],wrap=b['row'],mark=a['mark'],limit=limit,kind=kind,stars=stars))
                yield 'summary',stats(w,kind,trim,sample,('star' if stars else 'all')+('_length' if limit else '_count'),g)
                if w==15 and not trim and sample=='all':
                    for t in g:yield 'ranking',t
    if w==15 and not trim:
        for t in contrast:yield 'turns',dict(t,kind=kind)
def stats(w,kind,trim,sample,name,g):
    f=defaultdict(list)
    for t in g:f[t['scan']].append(t['score'])
    vals=[mean(v) for v in f.values()]
    return dict(width=w,kind=kind,trim=trim,sample=sample,test=name,n=len(g),up=sum(t['score']>0 for t in g),down=sum(t['score']<0 for t in g),
        difference=round(mean(t['score'] for t in g),5) if g else '',scans=len(f),equal_scan=round(mean(vals),5) if g else '')
def main():
    rs=list(extract(edition()))
    results=defaultdict(list)
    for w in [15,10,20]:
        main=[t for r,meta in rs for t in spots(r,meta,w)]
        if w==15:
            write(OUT/'candidates.tsv',main)
            write(OUT/'lines.tsv',[a for r,a in rs])
        for kind in ('pair','triple','six'):
            for trim in (0,6):
                for f,row in score([a for r,a in rs],main,w,kind,trim):results[f].append(row)
    for f,group in results.items():write(OUT/(f+'.tsv'),group)
if __name__=='__main__':main()

