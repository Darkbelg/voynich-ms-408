"""An alternative ingredient between the two outer groups. See centre-plan.md."""
from variants import contexts
from turn import Y
from captions import *
from itertools import permutations

def run():
    pp=pages()
    ctx=dict(contexts(pp))
    ctx={k:v for k,v in ctx.items() if k.startswith('H') or '-' in k}
    ordinary={str(k):[l for l in ll if l and l[0].kind=='line'] for k,ll in pp.items()}
    picks=[x for x in rows(HERE/'ointment.tsv') if x['control']=='0']
    key={m.ink:m for ll in pp.values() for l in ll for m in l if not m.part}
    totals=[];positions=[];controls=[];triples=[];counts=[];cold=[];focus=[]
    for strict,mode in product((1,0),('index','trial','window')):
        def code(i,n):
            return seq([key[j] for j in range(i,i+n)],strict)
        # Reuse the recorded proposals including unresolved book tips.
        rules={'house':code(93003017,2),'other':code(108004017,4),'lily':forms['lily'],
               'lily_t':forms['lily_pref'],'poppy':forms['poppy'],'sorrel':code(162305001,6),
               'cross':Y,'bowl':code(93003019,3)}
        rules['sorrel_t']=('G1',)+rules['sorrel']
        for x in picks:
            if int(x['strict'])==strict:rules['prior' if x['plant']=='H094' else 'burdock']=tuple(x['nominee'].split())
        settings=dict(strict=strict,mode=mode)
        assert rules['house']==('G64','G13.1' if strict else 'G13')
        assert rules['other']==('G2','G87','G64','G75')
        for area,groups in [('selected',ctx),('scan',ordinary)]:
            # pos = [inclusive start, exclusive end) in units, or book positions for window.
            occ=defaultdict(lambda:defaultdict(list))
            for k,ll in groups.items():
                off=0
                for l in ll:
                    if mode=='window':
                        for i in range(len(l)):
                            for size in (2,3,4,5,6,7):
                                mm=l[i:i+size]
                                if len(mm)<size or not all(m.certain for m in mm):break
                                z=seq(mm,strict)
                                if z in rules.values():occ[z][k].append((off+i,off+i+size,l[0].line,mm))
                        off+=len(l)
                    else:
                        for mm in units([l],mode):
                            if all(m.certain for m in mm):
                                z=seq(mm,strict)
                                if z in rules.values() or (area=='selected' and len(z)==2):
                                    occ[z][k].append((off,off+1,l[0].line,mm))
                            off+=1
            base=dict(**settings,area=area)
            for name,q in rules.items():
                per=occ[q]
                counts.append(dict(**base,name=name,codes=' '.join(q),hits=sum(map(len,per.values())),contexts=len(per),
                                   herbals=sum(k.startswith('H') for k in per),stars=sum('-' in k for k in per)))
                if area=='scan':
                    for k,v in per.items():
                        for i,j,n,mm in v:
                            positions.append(dict(**settings,name=name,scan=k,line=n,left=i,right=j,ink=addr(mm),box=boxes(mm),detail=' '.join(seq(mm))))
            if area=='selected' and mode!='window':
                for name in ['house','cross','bowl','other']:
                    for k in ['H003','H010','H089','H094','H121','H024','H076','H102','H109','H123']:
                        cold.append(dict(**settings,name=name,context=k,ink=' / '.join(addr(v[3]) for v in occ[rules[name]].get(k,[]))))
            def in_order(qs):
                lists=[occ[q] for q in qs]
                for k in sorted(set.intersection(*(set(d) for d in lists))):
                    for loc in product(*(d[k] for d in lists)):
                        gaps=[b[0]-a[1] for a,b in zip(loc,loc[1:])]
                        if min(gaps)<0:continue
                        same=len(set(z[2] for z in loc))==1
                        yield k,gaps,same,loc
            def record(names):
                full=' '.join(names)
                selected=list(in_order([rules[s] for s in names]))
                adjacent=set();near=set();same=set();anywhere=set()
                for k,gaps,row,loc in selected:
                    anywhere.add(k)
                    if row:same.add(k)
                    if max(gaps)<=2:near.add(k)
                    if max(gaps)==0:adjacent.add(k)
                    if len(names)==3 or names[0].startswith('sorrel') or max(gaps)<=2:
                        triples.append(dict(**base,query=full,context=k,gaps=' '.join(map(str,gaps)),row=int(row),
                                      ink=' / '.join(addr(x[3]) for x in loc),boxes=' / '.join(boxes(x[3]) for x in loc)))
                totals.append(dict(**base,query=full,adjacent=len(adjacent),near=len(near),same_row=len(same),
                                   anywhere=len(anywhere),contexts=' '.join(sorted(anywhere))))
            for h in ('house','prior','other'):
                for lily in ('lily','lily_t'):
                    for order in permutations((h,lily,'poppy')):record(order)
                    record((h,lily))
                record(('poppy',h,'burdock'))
                record(('poppy',h))
                record((h,'poppy'))
                record((h,'burdock'))
                for sor in ('sorrel','sorrel_t'):
                    record((sor,h))
            for sor in ('sorrel','sorrel_t'):
                for pair in ('bowl','cross','poppy','lily','lily_t'):
                    for order in permutations((sor,pair)):record(order)
            if area=='selected' and mode!='window':
                def freq(q):return sum(map(len,occ[q].values()))
                f=freq(rules['house'])
                for q in sorted(list(occ)):
                    if len(q)!=2 or not (f<=2*freq(q) and freq(q)<=2*f):continue
                    for lily in ('lily','lily_t'):
                        matches=list(in_order([q,rules[lily],rules['poppy']]))
                        controls.append(dict(**settings,term=' '.join(q),lily=lily,house=int(q==rules['house']),n=freq(q),
                                       near=sum(max(g)<=2 for k,g,s,l in matches),anywhere=len(matches),
                                       contexts=' '.join(sorted({k for k,g,s,l in matches}))))
            if area=='scan' and mode!='window':
                for scan in ('162','199','202'):
                    for name,q in rules.items():
                        if name not in ('sorrel','sorrel_t','house','poppy','bowl','cross','lily','lily_t'):continue
                        for i,j,n,mm in occ[q].get(scan,[]):
                            focus.append(dict(**settings,scan=scan,name=name,line=n,start=i,ink=addr(mm),box=boxes(mm)))
    for name,obj in [('tests',totals),('hits',triples),('counts',counts),('controls',controls),('cold',cold),
                     ('ink',positions),('focus',focus)]:output('centre-'+name,obj)

if __name__=='__main__':run()

