"""Repeated plant part, repeated dose or common ending? Tests from seeds-plan.md."""
from variants import contexts
from juice import probability
from captions import *
tail=('G87','G54')
poppy=forms['poppy']

def run():
    pp=pages()
    h=dict(contexts(pp))
    name={id(m):k for k,ll in h.items() if k.startswith('H') or '-' in k for l in ll for m in l}
    dr=plants()
    training={r['id']:(r['plant'],r['stratum']) for r in rows(HERE/'strata.tsv') if r['plant']!='8'}
    reserve={k:(str(dr[k]['plant']),'all') for k in ('H009','H037','H040','H091','H122')}
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    blocks=[];tails=[];joins=[];tests=[];detail=[];summary=[];beginnings=[];brackets=[]
    for mode in ('index','trial'):
        per=defaultdict(list)
        counts=defaultdict(Counter)
        frag=defaultdict(Counter)
        starts=defaultdict(set)
        near=Counter()
        candidates={('G64',),('G87','G3'),('G4',),('G2',),('G5',)}
        before=defaultdict(Counter)
        for scan,ll in pp.items():
            for l in ll:
                if not l or l[0].kind!='line':continue
                uc=list(units([l],mode))
                z=[seq(u) if all(m.certain for m in u) else () for u in uc]
                for i,q in enumerate(z):
                    u=uc[i]
                    k=name.get(id(u[0]),'')
                    if name.get(id(u[-1]),'')!=k:k=''
                    # Keep scan and row controls even outside a study context.
                    if k:per[k].append((u,q))
                    if len(q)<3:continue
                    p=q[-2:]
                    if q[:-2] in candidates and scan!=83:before[q[:-2]][p]+=1
                    if p==tail and k:starts[k].add(q[:-2])
                    seen=set()
                    for j in range(i,len(z)):
                        r=z[j]
                        if len(r)<3 or r[-2:]!=p or r in seen:break
                        seen.add(r)
                        n=len(seen)
                        counts[p][n]+=1
                        if u[0].seg==uc[j][-1].seg:frag[p][n]+=1
                        if p==tail and n>=2 and k and name.get(id(uc[j][-1]),'')==k:near[k]+=1
                        if n<3:continue
                        allm=sum(uc[i:j+1],[])
                        prior=[b for b in range(i) if z[b]==poppy]
                        later=[b for b in range(j+1,len(z)) if z[b]==poppy]
                        blocks.append(dict(mode=mode,scan=scan,context=k,line=l[0].line,first=i,length=n,ending=' '.join(p),
                          prior=i-prior[-1]-1 if prior else '',later=later[0]-j-1 if later else '',inside=int(poppy in seen),
                          one_strip=int(u[0].seg==uc[j][-1].seg),ink=' / '.join(addr(v) for v in uc[i:j+1]),
                          box=boxes(allm),forms=' / '.join(' '.join(t) for t in z[i:j+1])))
        for p,c in sorted(counts.items()):
            tails.append(dict(mode=mode,ending=' '.join(p),n=c[1],pairs=c[2],three=c[3],four=c[4],longest=max(c),
                              single_strip_three=frag[p][3],single_strip_four=frag[p][4]))
        for q,c in sorted(before.items()):
            for p,f in c.most_common():
                beginnings.append(dict(mode=mode,start=' '.join(q),ending=' '.join(p),n=f,total=sum(c.values())))
        for area,panels in [('herbal',[k for k in h if k.startswith('H')]),('star',[k for k in h if '-' in k])]:
            measures=Counter()
            for k in panels:
                pairs=per[k]
                us=[x for x,t in pairs]
                z=[t for x,t in pairs]
                pop=[i for i,q in enumerate(z) if q==poppy]
                sets=Counter()
                has=set()
                for n,q in enumerate(z):
                    if len(q)>=3 and q[-2:]==tail:
                        if any(abs(n-i)==1 for i in pop):has.add('single_adjacent')
                        if len(pop)>1 and any(abs(n-i)==1 for i in pop):
                            has.add('repeated_name')
                            brackets.append(dict(mode=mode,context=k,term=addr(us[n]),poppy=' / '.join(addr(us[i]) for i in pop)))
                    tri=z[n:n+3]
                    if len(set(tri))!=3 or not all(len(t)>=3 and t[-2:]==tail for t in tri):continue
                    has.add('three')
                    if pop:
                        has.add('three_and_name')
                        if any(n-3<=i<=n+5 for i in pop):has.add('three_near')
                        if any(n-1<=i<=n+3 for i in pop):has.add('three_adjacent')
                    for j,(a,b) in enumerate(zip(z,z[1:])):
                        if min(len(a),len(b))<3 or a==b or a[-2:]!=b[-2:] or a[-2:]==tail:continue
                        x={r[:-2] for r in tri}&{a[:-2],b[:-2]}
                        if not x:continue
                        order='forward' if n<j else 'reverse'
                        has.add(order)
                        joins.append(dict(mode=mode,context=k,order=order,first=n,other=j,
                          shared=' / '.join(' '.join(v) for v in sorted(x)),distance=(j-n-3 if n<j else n-j-2),
                          first_ink=' / '.join(addr(u) for u in us[n:n+3]),other_ink=' / '.join(addr(u) for u in us[j:j+2])))
                measures.update(has)
            summary.append(dict(mode=mode,area=area,contexts=len(panels),
                                  **{field:measures[field] for field in ('single_adjacent','repeated_name','three','three_and_name','three_adjacent','three_near','forward','reverse')}))
        for sample,panels in [('initial',training),('reserve',reserve)]:
            for t in ('seed','syrup','cold','flower'):
                for measure in ('one','two','together'):
                    items=[]
                    for k,(plant,g) in panels.items():
                        tag=props[t][plant]=='attested'
                        yes=bool(near[k]) if measure=='together' else len(starts[k])>=(2 if measure=='two' else 1)
                        detail.append(dict(mode=mode,sample=sample,term=t,measure=measure,context=k,tag=int(tag),
                                           hit=int(yes),starts=len(starts[k]),pairs=near[k]))
                        items.append((tag,yes,g))
                    strata=[]
                    for g in sorted({w for x,y,w in items}):
                        sub=[(x,y) for x,y,w in items if w==g]
                        strata.append((len(sub),sum(x for x,y in sub),sum(y for x,y in sub)))
                    hits=sum(x and y for x,y,w in items);known=sum(x for x,y,w in items)
                    tests.append(dict(mode=mode,sample=sample,term=t,measure=measure,hits=hits,tagged=known,other_hits=sum(not x and y for x,y,w in items),
                                    other=len(items)-known,p=probability(strata,hits)))
    for r in tests:r['adjusted']=min(1,r['p']*len(tests))
    output('seeds-joins',joins,'mode context order first other shared distance first_ink other_ink'.split())
    output('seeds-brackets',brackets,'mode context term poppy'.split())
    for tag,data in [('blocks',blocks),('tails',tails),('summary',summary),('tests',tests),('detail',detail),('starts',beginnings)]:
        output('seeds-'+tag,data)

if __name__=='__main__':run()

