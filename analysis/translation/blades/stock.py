from leek import *
ring=('G87','G3','G87','G54')
bowl=('G13.2',)
high=('G57','G8','G8','G63')
bare=('G2',)+F[1:]
def variants():
    return dict(arch=T,ring=ring,ab=T+bowl,rb=ring+bowl,ah=T+high,rh=ring+high,
        flip=T+bowl+ring+bowl,reverse=ring+bowl+T+bowl,bare=bare,marked=F)
def tests(pp):
    dr,refs,texts=landmarks(pp)
    tag=defaultdict(set)
    for r in rows(HERE.parent/'herbal-index/choices.tsv'):
        for k in r['targets'].split('|'):
            for key,needle in [('atlas' if r['id'].startswith('atlas-') else 'earlier','mandra'),('rival','ginseng')]:
                if needle in (r['common']+' '+r['taxon']).lower():tag[k].add(key)
    parts={r['id']:r['agree'] for r in rows(D/'class.tsv')}
    locations=[];results=[];twins=[];allink=[];links=[]
    for mode in ('index','trial','line'):
        for k in sorted(dr.keys()|texts.keys()):
            n=Counter()
            for l in texts.get(k,[]):
                z=word(l)
                U=list(units([l],mode))
                heads={u[0].ink for u in U}
                ends={u[-1].ink for u in U}
                for name,query in variants().items():
                    for i in span(z,query):
                        g=l[i:i+len(query)]
                        if mode!='line':
                            if g[0].ink not in heads or g[-1].ink not in ends:continue
                            if len(query)==4 and g not in U:continue
                        if clean(g):n[name]+=1
                        locations.append(dict(mode=mode,place=k,term=name,**location(g)))
            results.append(dict(mode=mode,place=k,available=int(k in texts),tag=string(sorted(tag[k])),
                    part=parts.get(k,''),**{t:n[t] for t in variants()}))
    for s,ll in pp.items():
        for l in ll:
            z=word(l)
            for name,q in variants().items():
                if len(q)<5:continue
                for i in span(z,q):
                    g=l[i:i+len(q)]
                    twins.append(dict(term=name,kind=l[0].kind,**location(g)))
            for i in span(z,F[1:]):
                if not i:continue
                start=i-1;end=i+3
                g=l[start:end]
                if not clean(g):continue
                for mode in ('index','trial','line'):
                    U=list(units([l],mode))
                    if mode!='line' and g not in U:continue
                    record=dict(mode=mode,kind=l[0].kind,mark=z[start],
                            prev=string(z[max(0,start-3):start]),after=string(z[end:end+3]),**location(g))
                    allink.append(record)
                    for key,v in [('hooks',milk),('amount',('G13.1',)),('amount_then',('G13.1','G75'))]:
                        for d,h in [('right',l[end:end+len(v)]),('left',l[max(0,start-len(v)):start])]:
                            if word(h)!=v or not clean(h):continue
                            if mode!='line' and (h[:1] if key=='amount_then' else h) not in U:continue
                            if mode!='line' and key=='amount_then' and h[1].ink not in {u[0].ink for u in U}:continue
                            links.append(dict(which=key,direction=d,other=addr(h),**record))
    put('stock',results);put('stock-ink',locations);put('stock-pairs',twins);put('bridges',allink);put('bridge-neighbours',links)
if __name__=='__main__':tests(pages())
