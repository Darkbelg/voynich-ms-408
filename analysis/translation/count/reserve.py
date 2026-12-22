from leaves import *
def verify(pp):
    for line in (D/'leaves.sha256').read_text().splitlines():
        h,f=line.split()
        assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h,f
    h=herbal(pp,plants())
    controls={k:x for k,x in h.items() if k not in ('H051','H079','H083','H087','H119','H057','H120')}
    data=[];brief=[];by={};first=[]
    for strict,mode in itertools.product((1,0),('index','trial','line')):
        @functools.lru_cache(None)
        def cohort(side,z):
            a=sideq(tuple(z.split()),side)
            return {k:mm for k,ll in h.items() if (mm:=list(support(ll,side,a,strict,mode)))}
        def located(found):
            return ' / '.join(map(addr,found))
        def hits(side,z,w):
            r=sideq(seq(w,strict),side)
            p=sideq(tuple(z.split()),side)
            return int(len(w)>=len(p)+2 and all(m.certain for m in w) and r[:len(p)]==p)
        visited=set()
        for r in rows(D/'compound.tsv'):
            if r['strict']!=str(strict) or r['mode']!=mode or not (r['H047'] or r['H011']):continue
            side=r['side'];z=r['leaf'];five=r['five']
            key=(side,z,five)
            if key in visited:continue
            visited.add(key)
            c=cohort(side,z)
            new=dict(strict=strict,mode=mode,side=side,leaf=z,five=five,first_site=r['ink'],
                numerals=r['pages'],controls=sum(k in c for k in controls),h057=located(c.get('H057',[])),
                h120=located(c.get('H120',[])),controls_total=len(controls))
            for k in ('H057','H120','H047','H011'):
                u=list(units(h[k],mode if mode!='line' else 'index'))
                for n in (1,2):
                    w=sum(u[:n],[])
                    new[k+'_'+str(n)]=hits(side,z,w) if k in ('H057','H120') else hits('last' if side=='first' else 'first',five,w)
                    by[k,mode,n]=dict(id=k,mode=mode,n=n,ink=addr(w),box=boxes(w),codes=' '.join(seq(w)))
            data.append(new)
    out('compound-reserve',data)
    out('openings',by.values())
def chance(pp):
    # Exhaust all ordered alternative caption pairs and all botanical opening positions.
    h=herbal(pp,plants())
    controls={k:x for k,x in h.items() if k not in ('H051','H079','H083','H087','H119')}
    dr={r['id']:r for r in rows(D/'leaves.tsv') if r['status']=='clear' and r['confident']=='1'}
    ink={addr([m]):m for ll in pp.values() for l in ll for m in l}
    outcome=[]
    for strict,mode,n in itertools.product((1,0),('index','trial'),(1,2)):
        cap={k:seq([ink[x] for x in r['ink'].split()],strict) for k,r in dr.items()}
        def pos(ll):
            uu=list(units(ll,mode))
            if len(uu)<n or (n>1 and uu[0][-1].line!=uu[1][0].line):return ()
            z=sum(uu[:n],[])
            return seq(z,strict) if all(m.certain for m in z) else ()
        cc=defaultdict(set)
        for k,ll in controls.items():
            w=pos(ll)
            for i in range(2,len(w)-1):cc[w[:i]].add(k)
        full=anyhit=matches=outcomes=opps=0
        for a,b in itertools.permutations(cap.values(),2):
            outcomes+=1
            if a==b:full+=1
            supports=set()
            for i in range(2,len(a)-1):
                leaf=a[i:]
                if len(b)>=len(leaf)+2 and b[-len(leaf):]==leaf and b!=a:
                    supports|=cc[a[:i]]
            opps+=len(controls)
            anyhit+=bool(supports)
            matches+=len(supports)
        outcome.append(dict(strict=strict,mode=mode,n=n,clear=len(cap),pairs=outcomes,full=full,
            pairs_supported=anyhit,triples=opps,triples_supported=matches))
    out('compound-controls',outcome)
if __name__=='__main__':
    pp=pages()
    verify(pp)
    chance(pp)
