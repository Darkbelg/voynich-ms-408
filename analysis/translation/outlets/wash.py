from parallel import *
def sequence_counts(g):
    i=0
    while i<len(g):
        m=g[i]
        if m.startswith('G13.'):
            yield 'slant',int(re.match(r'G13\.(\d+)',m)[1]),g[:i]+('G13.#',)+g[i+1:]
        if m in ('G296','G8'):
            j=i+1
            while j<len(g) and g[j]==m:j+=1
            yield 'cup' if m=='G296' else 'loose',j-i,g[:i]+(m+'#',)+g[j:]
            i=j
        else:i+=1
def rdict(u,v):
    return dict(first=addr(u),first_box=boxes(u),last=addr(v),last_box=boxes(v))
def run(pp):
    cp=caption_list(pp);ll=prepare(pp,cp)
    star={(int(r['scan']),j):r['start'] for r in rows(HERE/'formulas/stars.tsv') if r['rule']=='group' and r['pooled']=='1' for j in range(int(r['start']),int(r['end'])+1)}
    main=[];samples=[];timing=[];herbs=[];checks=[];rev=[]
    for mode in ['index','trial']:
        lily,daisy=[{code(u) for u in units(ll[i],mode) if ok(u) and len(u)>=3} for i in [6,160]]
        for s,lines in ll.items():
            U=list(units(lines,mode))
            z=[code(u) if ok(u) else () for u in U]
            pre=('G1',)
            for pair,other in [('liquids',N),('counts',O)]:
                for form in ('pointed','either'):
                    qualify=lambda a:a[1:] if a[:1]==pre else a if form=='either' else ()
                    terms=[(i,qualify(g)) for i,g in enumerate(z) if qualify(g) in (M,other)]
                    for n,hot in product([4,5],[M,other]):
                        cnt=both=shared=inside=full=0
                        for i in range(len(terms)-n+1):
                            section=terms[i:i+n]
                            if any((v==hot)!=(j%2!=n%2) for j,(k,v) in enumerate(section)):continue
                            idx=[k for k,v in section]
                            if idx[-1]-idx[0]>=130:continue
                            cnt+=1;both+=int(all(z[k][0]=='G1' for k in idx))
                            def near(k):
                                return [j for j in range(max(0,k-5),min(k+6,len(z))) if len(z[j])>=4 and z[j] not in [M,other,pre+M,pre+other]]
                            extra=[]
                            if n==5:
                                extra=[(j,k) for j,k in product(near(idx[0]),near(idx[2])) if j<k and z[j]==z[k]]
                            same=star.get((s,U[idx[0]][0].line),'')
                            if same!=star.get((s,U[idx[-1]][0].line),None):same=''
                            shared+=bool(extra);inside+=bool(same);full+=int(bool(extra and same))
                            samples.append(dict(mode=mode,pair=pair,form=form,n=n,hot='cup' if hot==M else 'alternative',scan=s,
                                gaps=' '.join(str(b-a-1) for a,b in zip(idx,idx[1:])),star=same,
                                terms=' / '.join(addr(U[k]) for k in idx),boxes=' / '.join(boxes(U[k]) for k in idx),
                                extra=' / '.join(addr(U[j])+' + '+addr(U[k]) for j,k in extra)))
                        main.append(dict(mode=mode,pair=pair,form=form,n=n,hot='cup' if hot==M else 'alternative',scan=s,count=cnt,pointed=both,extra=shared,star=inside,both=full))
            pool=[];pnames=('G87','G3','G296','G296','G87','G63')
            for i,g in enumerate(z):
                if z[i:i+2]==[pre+M,pre+N]:pool.append(i+2)
                if g in (pnames,pre+pnames,pnames+('G13.2',),pre+pnames+('G13.2',)):
                    ix=[j for j in range(i+1,min(i+13,len(U))) if U[j][0].line<=U[i][0].line+1 and z[j][:4]==('G64','G57','G8','G63')]
                    for j in ix or [None]:
                        after=set(z[j+1:j+13]) if j else set()
                        herbs.append(dict(mode=mode,full=int(g[-1]=='G13.2'),ivy=addr(U[j]) if j else '',ashes=' / '.join(sorted(string(x) for x in after&set(z[i+1:j]) if x)),
                            lily=' / '.join(sorted(map(string,lily&after))),daisy=' / '.join(sorted(map(string,daisy&after))),both=' / '.join(sorted(map(string,lily&daisy&after))),**loc(U[i])))
                if g==pre+N:
                    for j in [i+1,i+2,i+3]:
                        if j>=len(z)-1 or z[j]!=pre+M:continue
                        key=z[j+1]
                        rev.append(dict(mode=mode,gap=j-i-1,change=' / '.join(map(string,z[i+1:j])),next=string(key),predicted=int(key in (B,('G54',)+M[1:])),
                            single=int(U[i][0].line==U[j+1][-1].line),**loc(sum(U[i:j+2],[]))))
            by=defaultdict(Counter)
            for i,g in enumerate(z):
                for kind,n,stem in sequence_counts(g):
                    if n>=3:by[kind][n]+=1
                    if n!=3:continue
                    local=any(k<=i<k+130 for k in pool)
                    four=i+2<len(z) and bool(z[i+1]) and (kind,4,stem) in sequence_counts(z[i+2])
                    earlier=i>1 and four and z[i-1]==z[i+1] and (kind,2,stem) in sequence_counts(z[i-2])
                    if four:by[kind]['pair']+=1
                    if earlier:by[kind]['trio']+=1
                    if local or four:
                        timing.append(dict(mode=mode,series=kind,stem=string(stem),local=int(local),four=int(four),prior=int(earlier),**loc(sum(U[i-2 if earlier else i:i+3],[]))))
            for k in ['cup','slant','loose']:
                checks.append(dict(mode=mode,scan=s,series=k,three=by[k][3],four=by[k][4],pair=by[k]['pair'],trio=by[k]['trio']))
    put('alternation',main)
    put('alternation-ink',samples)
    put('herbs',herbs)
    put('progression',checks)
    put('progression-ink',timing)
    put('reverse',rev)
if __name__=='__main__':run(pages())
