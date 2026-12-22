"""Third names, changing order and the near repeats of F113."""
from variants import *
def near(a,b):
    if len(a)==len(b):return sum(i!=j for i,j in zip(a,b))<=1
    if len(a)<len(b):return near(b,a)
    return len(a)==len(b)+1 and any(a[:i]+a[i+1:]==b for i in range(len(a)))
def run():
    pp=pages()
    ink={m.ink:m for ll in pp.values() for l in ll for m in l if not m.part}
    labels={}
    for r in rows(HERE/'labels/register.tsv'):
        if r['id'] not in ['F027','F110'] and (r['status']!='clear' or r['tentative'] or r['open']):continue
        if not all(i.isdigit() and int(i) in ink for i in r['ink'].split()):continue
        mm=[ink[int(i)] for i in r['ink'].split()]
        if all(m.certain for m in mm):labels[r['id']]=mm
    training=['H089','H121']
    ctx=dict(contexts(pp))
    for n in (15,19):ctx[f'F153+162:{n}']=select(pp[178],lambda m:10<=m.seg<=n and m.kind=='line')
    extras={'F173','F027','F117','F186','F110'}
    book={str(s):[l for l in ll if l and l[0].kind=='line'] for s,ll in pp.items()}
    stamps=[];orders=[];evidence=[];control=[];neighbors=[];nearby=[]
    for strict in (1,0):
        tags={k:seq(labels[k],strict) for k in sorted(extras)}
        tags.update({k:forms[k] for k in ('strawberry','plantain','plantain_short','next','lily','lily_pref','poppy','F113')})
        lookup={v:k for k,v in tags.items()}
        for domain,groups in [('contexts',ctx),('book',book)]:
            for mode in ('index','row'):
                hits=defaultdict(list);pcs=defaultdict(lambda:defaultdict(set))
                for k,ll in groups.items():
                    for row,l in enumerate(ll):
                        us=list(units([l]))
                        for i,m in enumerate(l):
                            if mode=='index' and not m.before:continue
                            for size in range(3,9):
                                if i+size>len(l):break
                                u=l[i:i+size]
                                if not all(x.certain for x in u):break
                                if mode=='index' and not (u[-1].after and m.word==u[-1].word):continue
                                q=seq(u,strict)
                                tag=lookup.get(q)
                                if domain=='contexts' and k.startswith('H') and (size==4 or size==5 and q[0]=='G1'):
                                    pcs[q[-4:]][k].add((row,i+size-4,i+size))
                                if domain=='contexts' and mode=='index':
                                    if near(q,tags['F113']):
                                        nearby.append(dict(strict=strict,context=k,query=' '.join(q),ink=addr(u),box=boxes(u)))
                                    if k in training and tag in ['lily','lily_pref','poppy']:
                                        j=next(j for j,run in enumerate(us) if run[0] is m)
                                        for step in (-1,1):
                                            nb=us[j+step] if 0<=j+step<len(us) else []
                                            neighbors.append(dict(strict=strict,context=k,name=tag,ink=addr(u),step=step,
                                                other=' '.join(seq(nb,strict)),other_ink=addr(nb)))
                                if tag:
                                    hits[k,tag].append((row,i,i+size,addr(u)))
                                    if domain=='book' and mode=='row' and tag in extras|{'next'}:
                                        evidence.append(dict(strict=strict,scan=k,tag=tag,exact=int(m.before and u[-1].after and m.word==u[-1].word),ink=addr(u),box=boxes(u),variants=' '.join(seq(u))))
                def first(k,keys):
                    chosen=[]
                    for key in keys:
                        p=next((x for x in hits[k,key] if not chosen or chosen[-1][0]<x[0] or chosen[-1][0]==x[0] and chosen[-1][2]<=x[1]),None)
                        if not p:return []
                        chosen.append(p)
                    return chosen
                plans=[]
                for b in ('plantain','plantain_short','F186'):
                    for t in ('F173','F027'):
                        plans.extend([(t,'strawberry',b),('strawberry',b,t),('F117','strawberry',b,t)])
                    plans.extend([('F117','strawberry',b),('strawberry',b),('next',b),('next',b,'lily'),('next',b,'lily_pref')])
                if domain=='contexts':
                    plans.extend([('lily','poppy'),('lily_pref','poppy'),('poppy','lily'),('poppy','lily_pref'),('F110','F113')])
                for keys in plans:
                    pages0=[]
                    for k in groups:
                        spots=first(k,keys)
                        if not spots:continue
                        pages0.append(k)
                        orders.append(dict(domain=domain,strict=strict,mode=mode,query=' '.join(keys),page=k,within_one_line=int(spots[-1][0]-spots[0][0]<=1),
                                           rows=' '.join(str(x[0]+1) for x in spots),ink=' / '.join(x[3] for x in spots)))
                    stamps.append(dict(domain=domain,strict=strict,mode=mode,query=' '.join(keys),total=len(pages0),pages=' '.join(pages0)))
                if domain!='contexts':continue
                def score(q):
                    return [k for k in training if any(u[0]<v[0] or u[0]==v[0] and u[2]<=v[1] for u,v in product(pcs[q].get(k,[]),hits[k,'poppy']))]
                nref=sum(map(len,pcs[tags['lily']].values()))
                clear={seq(v,strict) for k,v in labels.items() if len(v)==4 and k not in extras}
                for q in sorted(set(pcs)|clear):
                    n=sum(map(len,pcs[q].values()))
                    if q not in clear and not nref<=2*n<=4*nref:continue
                    control.append(dict(strict=strict,mode=mode,q=' '.join(q),caption=int(q in clear),frequency=n,matched=int(nref<=2*n<=4*nref),
                                      pages=' '.join(score(q)),both=int(len(score(q))==2)))
    for name,lst in [('third',stamps),('third-hits',orders),('third-ink',evidence),('near-roots',nearby),('pop-neighbours',neighbors),('pop-controls',control)]:
        output(name,lst)
if __name__=='__main__':run()
