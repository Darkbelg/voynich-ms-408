"""Two comparisons prompted by runs of a common ending, and the precise order test."""
from variants import contexts
from juice import probability
from captions import *
from itertools import permutations, combinations

def run():
    pp=pages()
    h=dict(contexts(pp))
    samples={k:ll for k,ll in h.items() if k.startswith('H') or '-' in k}
    samples.update(F203_204=select(pp[180],lambda m:19<=m.seg<=23),F153_162=select(pp[178],lambda m:10<=m.seg<=19))
    where={id(m):k for k,ll in samples.items() for l in ll for m in l}
    training={r['id']:(r['plant'],r['stratum']) for r in rows(HERE/'strata.tsv') if r['plant'] not in ('1','8')}
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    tail=('G87','G54')
    other=('G64','G75')
    start=('G3','G296','G296')
    trio=(forms['lily'],('G5',)+tail,('G3',)+tail)
    back=(forms['lily'],('G4',)+tail,('G2',)+tail)
    measures={'first':trio[:1],'middle':trio[1:2],'last':trio[2:],'firstpair':trio[:2],
              'lastpair':trio[1:],'three':trio,'opposite':trio[::-1],'back':back,'borage':back[::-1]}
    for p in permutations(range(3)):measures[''.join(map(str,p))]=tuple(trio[i] for i in p)
    findings=[];tests=[];pageset=[];summaries=[];linked=[];table=[];syrups=[]
    for strict,mode in product((1,0),('index','trial')):
        params=dict(strict=strict,mode=mode)
        copies=defaultdict(list);modes=defaultdict(lambda:defaultdict(list))
        buckets=defaultdict(list)
        for scan,ll in pp.items():
            for l in ll:
                if not l or l[0].kind!='line':continue
                uc=list(units([l],mode))
                z=[seq(u,strict) if all(m.certain for m in u) else () for u in uc]
                if mode=='index':
                    for name,vv in [('ten',trio),('backward',back),('across',back[::-1])]:
                        q=sum(vv,())
                        for i in range(len(l)-len(q)+1):
                            mm=l[i:i+len(q)]
                            if seq(mm,strict)==q and all(m.certain for m in mm):
                                findings.append(dict(strict=strict,mode='window',name=name,scan=scan,context=where.get(id(mm[0]),''),
                                  ink=addr(mm),box=boxes(mm),strip=int(mm[0].seg==mm[-1].seg),detail=' '.join(seq(mm))))

                for i,u in enumerate(uc):
                    k=where.get(id(u[0]),'')
                    if k and k==where.get(id(u[-1]),''):buckets[k].append((u,z[i]))
                    for name,vv in measures.items():
                        if tuple(z[i:i+len(vv)])==vv:
                            mm=sum(uc[i:i+len(vv)],[])
                            if k==where.get(id(mm[-1]),''):modes[k][name].append(addr(mm))
                    t=tuple(z[i:i+3])
                    if len(t)!=3 or min(map(len,t))==0:continue
                    mm=sum(uc[i:i+3],[])
                    eq=[n for n in ('three','opposite','back','borage','021','102','120','201') if t==measures[n]]
                    if tuple(map(len,t))==tuple(map(len,trio)) and sum(a!=b for a,b in zip(sum(t,()),sum(trio,())))==1:
                        eq.append('one_change')
                        if k==where.get(id(mm[-1]),''):modes[k]['one_change'].append(addr(mm))
                    for name in eq:
                        findings.append(dict(**params,name=name,scan=scan,context=k,ink=addr(mm),box=boxes(mm),
                                  strip=int(mm[0].seg==mm[-1].seg),detail=' '.join(seq(mm))))
                    if min(map(len,t))>=3 and len(set(t))==3 and len({q[-2:] for q in t})==1:
                        copies[t].append((scan,mm))
        for k in samples:
            if k not in ('H003','H001','H010','H089','H094','H121','H072','F203_204','F153_162'):continue
            for name in list(measures)+['one_change']:
                pageset.append(dict(**params,name=name,context=k,count=len(modes[k][name]),ink=' / '.join(modes[k][name])))
        for t,vals in copies.items():
            for rev in (0,1):
                pairs=product(vals,copies.get(t[::-1],[])) if rev else combinations(vals,2)
                for (s,m),(r,n) in pairs:
                    if s==r or rev and r<s:continue
                    linked.append(dict(**params,ending=' '.join(t[0][-2:]),reverse=rev,scan=s,second=r,
                           same_strip=int(m[0].seg==m[-1].seg and n[0].seg==n[-1].seg),first_ink=addr(m),second_ink=addr(n)))

        for term in ('cold','black'):
            for name in ('first','middle','last','firstpair','lastpair','three','opposite'):
                items=[(props[term][n]=='attested',bool(modes[k][name]),g) for k,(n,g) in training.items()]
                strata=[]
                for g in sorted({w for x,y,w in items}):
                    sub=[(x,y) for x,y,w in items if w==g]
                    strata.append((len(sub),sum(x for x,y in sub),sum(y for x,y in sub)))
                hits=sum(x and y for x,y,w in items);known=sum(x for x,y,w in items)
                tests.append(dict(**params,term=term,name=name,hits=hits,tagged=known,other_hits=sum(not x and y for x,y,w in items),
                                    other=len(items)-known,p=probability(strata,hits)))
        for k,b in buckets.items():
            z=[q for u,q in b]
            table.append(dict(**params,context=k,first=z.count(start+tail),last=z.count(start+other),
               first_ink=' / '.join(addr(u) for u,q in b if q==start+tail),last_ink=' / '.join(addr(u) for u,q in b if q==start+other)))
            for i in range(len(b)-8):
                selected=z[i:i+9]
                if not all(selected):continue
                for direction in ['forward','reverse']:
                    nine=selected if direction=='forward' else selected[::-1]
                    a=nine[:3];e=nine[-2:]
                    if len(set(a))!=3 or len(set(e))!=2 or min(map(len,a+e))<3:continue
                    p=a[0][-2:];q=e[-1][-2:]
                    if p==q or any(w[-2:]!=p for w in a) or e[0][-2:]!=q:continue
                    syrups.append(dict(**params,context=k,direction=direction,first=' '.join(p),last=' '.join(q),
                         specific=int(p==tail and q==other),shared=int(a[0][:-2]==e[-1][:-2]),ink=' / '.join(addr(u) for u,z0 in b[i:i+9])))
    for r in tests:r['adjusted']=min(1,r['p']*len(tests))
    for tag,obj in [('ink',findings),('tests',tests),('predictions',pageset),('copies',linked),('starts',table),('order',syrups)]:
        output('series-'+tag,obj)
if __name__=='__main__':run()

