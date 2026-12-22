"""Replicate the narrow comparison under eight readings, then allow any two edits."""
from audit import *
def assign(w,style):
    if style=='expanded':
        w.codes=tuple(tuple(code for m in g for code in ([v or k for k,v,*_ in m.components] if m.components else [m.strict])) for g in w.marks)
    elif style=='pooled':
        w.codes=tuple(c.seq(g,False) for g in w.marks)
    else:w.assign(style)
def compare(ws,mode,style):
    by=defaultdict(list)
    for w in ws:
        assign(w,style)
        a,b=w.codes[:2]
        if a==b and len(a)>=3:by[a].append(w)
    for group,v in by.items():
        for x,y in combinations(v,2):
            if x.scan==y.scan:continue
            a,b=order(x,y)
            p,q=a.codes[2:]
            r,s=b.codes[2:]
            if len(q)>len(s):q,s=s,q
            near=len(q)>=2 and (q==s or any(1<i<len(s) for i in missing(q,s)))
            tail=p[1:]==r[1:] and len(p)>=4
            yield dict(mode=mode,style=style,**ps(a,b),same3=int(p==r),tail3=int(tail),same4=int(q==s),near4=int(near),
                       close=int(tail and near),exact=int(p==r and q==s),minimum3=int(near and len(p)>=3 and p[1:]==r[1:]))
def check(pp):
    expected=defaultdict(dict)
    cols='same3 tail3 same4 near4 close exact'.split()
    def signature(r):return tuple(int(r[k]) for k in cols)
    def pair(a,b):return tuple(sorted([int(a),int(b)]))
    for r in c.rows(D.parent/'crowns'/'comparison.tsv'):
        expected[r['mode'],r['style']][pair(*[r[k+'_ink'].split()[0].split('.')[0] for k in ('left','right')])]=signature(r)
    for mode in ('index','trial'):
        ws=list(windows(pp,mode))
        for style in ('strict','tips','pooled','expanded'):
            res=list(compare(ws,mode,style))
            assert expected[mode,style]=={pair(r['ink_a'],r['ink_b']): signature(r) for r in res}
            for cat in ('HF','rest','all'):
                v=[r for r in res if cat=='all' or (cat=='HF')==(r['collection']=='HF')]
                yield dict(mode=mode,style=style,collection=cat,n=len(v),**{k:sum(r[k] for r in v) for k in cols+['minimum3']},
                           pairs=' '.join(f"{r['ink_a']}/{r['ink_b']}" for r in v if r['minimum3']))
@lru_cache(maxsize=90000)
def distance(x,y):
    # Minimize edits, maximize retained marks in a tie. Record negative
    # retention to make comparison lexicographic. At two edits or less,
    # an extra edit cannot improve retention unless no substitution exists.
    if not x or not y:return len(x)+len(y),0
    if x==y:return 0,-len(x)
    if x[0]==y[0]:
        n,r=distance(x[1:],y[1:])
        return n,r-1
    n,r=min(distance(x[1:],y[1:]),distance(x[1:],y),distance(x,y[1:]))
    return n+1,r
def explore(ws):
    indices=defaultdict(list)
    for x in ws:
        sizes=tuple(map(len,x.codes))
        for i,j in combinations(range(4),2):
            key=i,j,x.codes[i],x.codes[j]
            for y in indices[key]:
                if x.scan==y.scan:continue
                if [k for k in range(4) if x.codes[k]==y.codes[k]][:2]!=[i,j]:continue
                if sum(abs(size-len(group)) for size,group in zip(sizes,y.codes))>2:continue
                scored=[distance(p,q) for p,q in zip(x.codes,y.codes)]
                edits=sum(n for n,v in scored)
                retain=-sum(v for n,v in scored)
                if edits<=2 and retain>=11:
                    a,b=order(x,y)
                    yield dict(**ps(a,b),edits=edits,retain=retain,by_group=' '.join(str(n) for n,v in scored),
                               fixed=sum(n==0 for n,v in scored),same_edges=int(a.edge()==b.edge()),
                               common_double=int(any(x.codes[m]==x.codes[m+1]==y.codes[m]==y.codes[m+1] and sizes[m]>=3 for m in range(3))))
            indices[key].append(x)
def main():
    pp=c.pages()
    put('sensitivity',list(check(pp)))
    ws=[w for w in windows(pp) if w.kind=='line' and min(map(len,w.marks))>=2 and sum(map(len,w.marks))>=11]
    for w in ws:w.assign('tips')
    n,links=denominator(ws)
    hits=list(explore(ws))
    def ids(r):return frozenset([int(r['ink_a']),int(r['ink_b'])])
    old={ids(r) for r in c.rows(D/'hits.tsv') if r['style']=='tips'}
    new={ids(r) for r in hits}
    assert old<=new and len(new)==len(hits)
    for r in hits:r['prior']=int(ids(r) in old)
    put('two-edits',hits)
    print(Counter(r['collection'] for r in hits))
    out=[]
    for cat,num in n.items():
        v=[r for r in hits if r['collection']==cat]
        out.append(dict(collection=cat,window_pairs=num,linked_pairs=links if cat=='HF' else '',hits=len(v),linked_hits=sum(r['link']==1 for r in v) if cat=='HF' else '',
                        edits0=sum(r['edits']==0 for r in v),edits1=sum(r['edits']==1 for r in v),edits2=sum(r['edits']==2 for r in v),
                        common_double=sum(r['common_double'] for r in v),first_control=sum(r['prior'] for r in v)))
    put('two-counts',out)
    extra=set.union(*[set(pair) for pair in new-old])-{int(r['id']) for r in c.rows(D/'evidence.tsv')}
    new_ev=[w.evidence() for w in ws if w.id in extra]
    assert len(new_ev)==len(extra)
    put('extra-evidence',new_ev)
    source_ids={int(r['order']) for r in c.rows(D/'sources.tsv')}|{r['scan'] for r in new_ev}
    assert source_ids<=set(photos) and all((D/photos[s]['file']).is_file() for s in source_ids)
    put('sources',[photos[s] for s in sorted(source_ids)])
if __name__=='__main__':main()
