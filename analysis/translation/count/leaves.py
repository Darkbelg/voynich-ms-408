from diagram import *
def captions(pp):
    photos=[{r['id']:r for r in rows(HERE/f)} for f in ('leaves-a/leaves.tsv','leaves-b/counts.tsv')]
    mm=defaultdict(list)
    for ll in pp.values():
        for l in ll:
            for m in l:mm[str(m.word)].append(m)
    data=[];matches=[]
    for d in rows(HERE/'drawings.tsv'):
        key=d['id']
        if not key.startswith('F'):continue
        a,b=[p[key] for p in photos]
        label=[x for w in d['labels'].split() for x in mm[w]]
        agreed=a['primary_count'] if a['strength']=='strong' and b['strength']=='clear' and a['primary_count']==b['count'] else ''
        q=dict(id=key,scan=d['scan'],a=a['count'],A=a['strength'],b=b['count'],B=b['strength'],agreed=agreed,
            status=d['label_status'],labels=d['labels'],ink=addr(label),box=boxes(label) if label else '',
            strict=' '.join(seq(label)),confident=int(bool(label) and all(m.certain for m in label)))
        if label:
            assert len({m.line for m in label})>=1
            q['starts']=test(indicators(label),next(forecasts())[0])
            v=seq(label,False)
            q['inside']=int(any(v[i:i+3]==('G87','G3','G296') for i in range(len(v)-2)))
            q['ray']=next((n for n in range(4) if v==('G87','G3')+n*('G296',)+('G87','G64','G75')),'')
            q.update(literals(label))
        data.append(q)
    assert len(data)==238
    out('leaves',data,list(dict.fromkeys(k for r in data for k in r)))
    return data
def sideq(z,k):return z if k=='first' else z[::-1]
def variants(n):
    assert n==('G63','G57','G8','G8','G57','G54','G57')
    for fourth,last,drop in itertools.product(('G8','G63'),('G57','G75'),(0,1)):
        if drop and last=='G75':continue # same six places
        z=n[:3]+(fourth,)+n[4:6]+(() if drop else (last,))
        for a in range(2,len(z)-1):
            for side in ['first','last']:
                bound=a if side=='first' else len(z)-a
                yield dict(fourth=fourth,tail='omit' if drop else last,split=a,gap=int(a==4),side=side),sideq(z,side)[:bound],sideq(z,side)[bound:]
def grouped(ll,mode):
    if mode=='line':
        for l in ll:
            for key,mm in itertools.groupby(l,key=lambda x:x.certain):
                if key:yield list(mm)
    else:
        for u in units(ll,mode):
            if all(m.certain for m in u):yield u
def match(mm,side,part,strict,relaxed):
    z=sideq(seq(mm,strict),side)
    size=len(part)
    for i in range(len(z)-size-1 if relaxed else 1):
        if z[i:i+size]!=part:continue
        for j in (range(i+size+2,len(z)+1) if relaxed else [len(z)]):
            other=z[i+size:j]
            if len(other)<2:continue
            yield other,sideq(sideq(mm,side)[i:j],side)
def support(ll,side,part,strict,mode):
    for w in grouped(ll,mode):
        z=sideq(seq(w,strict),side)
        s=len(part)
        for i in range(len(z)-s-1 if mode=='line' else 1):
            if z[i:i+s]==part and len(z)>=i+s+2:
                yield sideq(sideq(w,side)[i:i+s],side)
def text(x,side):return ' '.join(sideq(x,side))
def block(pp):
    ll=select(pp[178],lambda m:10<=m.seg<=19)
    z=[m for l in pp[179] for m in l if m.seg==101]
    variants_list=list(variants(seq(z)))
    print('context',[(r[0].seg,len(r)) for r in ll])
    print('near',[(addr(w),seq(w)) for w in list(units(ll))[:4]])
    h=herbal(pp,plants())
    controls={k:x for k,x in h.items() if k not in ('H051','H079','H083','H087','H119','H057','H120')}
    assert len(controls)==127
    d=[];ledger=[];first=[]
    for strict,mode in itertools.product((1,0),('index','trial','line')):
        @functools.lru_cache(None)
        def supporters(side,p):
            return {k:matches for k,context in controls.items() if (matches:=list(support(context,side,p,strict,mode)))}
        def locus(z):
            if all(178010001<=m.ink<=178010014 for m in z):return 'under'
            if all(m.seg==10 for m in z):return 'line'
            if all(m.seg<=15 for m in z):return 'six'
            return 'ten'
        for var,leaf,seven in variants_list:
            side=var['side']
            opp='last' if side=='first' else 'first'
            q=dict(strict=strict,mode=mode,**var,leaf=text(leaf,side),seven=text(seven,side))
            counts=Counter()
            for u in grouped(ll,mode):
                for five,mm in match(u,side,leaf,strict,mode=='line'):
                    if five==seven:continue
                    area=locus(mm)
                    counts[area]+=1
                    ctx=supporters(opp,five[::-1])
                    if not ctx and mode=='line':continue
                    targets={k:' / '.join(map(addr,ctx.get(k,[]))) for k in ('H047','H011')}
                    if any(targets.values()):counts['joined']+=1
                    ledger.append(dict(**q,area=area,five=text(five,side),ink=addr(mm),box=boxes(mm),**targets,
                        pages=len(ctx),controls=' '.join(ctx)))
            d.append(dict(**q,**{k:counts[k] for k in ['under','line','six','ten','joined']}))
    out('compound-tests',d)
    if ledger:out('compound',ledger)
    print('rows',len(ledger),sum(r['joined'] for r in d))
if __name__=='__main__':
    pp=pages()
    captions(pp)
    block(pp)
