"""Test the joint order, keeping the observed bands, competitors and previous groups."""
from common import *
from thirds import tables
from count import diagram
from orders import whole
def main():
    h,t,bands,labels=data()
    folios={int(r['run']):r['folio'] for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    selected=['Taurus','Gemini','Virgo','Libra']
    expected={k:v.split() for k,v in zip(signs,tables['xii']) if k in selected}
    base=dict(Venus='G87 G3 G13.2',Mercury='G2 G87 G3 G13.2',Saturn='G87 G3 G57 G54')
    cases=[];sites=[];perms=[];summary=[]
    for mode,slants in product(['index','trial','line'],['2','12']):
        meta=dict(unit=mode,slants=slants)
        present=defaultdict(set)
        local=defaultdict(set)
        before=defaultdict(set)
        for k,ll in t.items():
            for l in ll:
                z=seq(l)
                if k in signs:
                    b=next(j for j in range(1,5) if l in bands.get((k,j),[]))
                else:b=0
                for p,pat in base.items():
                    n=len(pat.split())
                    variants={tuple(pat.replace('.2','.'+i).split()) for i in slants}
                    for i in range(len(l)-n+1):
                        u=l[i:i+n]
                        if z[i:i+n] not in variants or not clean(u): continue
                        if mode!='line' and not whole(l,i,i+n,mode):continue
                        folio=folios[u[0].word] if b else ''
                        present[k,b].add(p)
                        local[k,b,p].add(folio)
                        label,v=previous(ll,u,mode)
                        prec=string(seq(v)) if clean(v) else ''
                        if prec:before[k,b,p].add(prec)
                        sites.append(dict(**meta,name=p,context=k,band=b,folio=folio,previous=label,prior=prec,**location(u)))
        nearby=Counter()
        for k in selected:
            for i,p in enumerate(expected[k],1):
                V=present[k,i]
                if p in V:nearby.update(before[k,i,p])
                cases.append(dict(**meta,sign=k,band=i,expected=p,found=string(sorted(V)),correct=int(p in V),
                      unique=int(V=={p}),folios=string(sorted(local[k,i,p])),preceding='|'.join(sorted(before[k,i,p]))))
        def rate(ls,layout):
            checks=[(p,present[v,i]) for k,v in zip(selected,ls) for p,i in zip(expected[k],layout)]
            return sum(p in V for p,V in checks),sum({p}==V for p,V in checks)
        seen=rate(selected,[1,2,3])
        allscores=[]
        for ls,layout in product(permutations(selected),permutations([1,2,3])):
            score=rate(ls,layout)
            allscores.append(score)
            perms.append(dict(**meta,names=string(ls),order=''.join(map(str,layout)),hits=score[0],unique=score[1]))
        for p in base:
            summary.append(dict(**meta,combined=seen[0],unique=seen[1],trials=len(allscores),ge=sum(x>=seen for x in allscores),
                 best_previous=max(nearby.values(),default=0),planet=p,
                 places=sum(p in present[k,b] for k in signs for b in range(1,5)),
                 botanical=sum(p in present[k,0] for k in h),predicted=string(k for k in plants_for.get(p,[]) if p in present[k,0])))
    pp=pages()
    stars=[]
    for s in (122,125):
        rows1=list(diagram.segments(pp,s))
        variants,_=diagram.metadata(s,rows1)
        for i,l in enumerate(rows1):
            z=seq(l)
            counts=[]
            for j in range(len(z)-1):
                if z[j:j+2]!=('G57','G54') or j>=2 and z[j-2:j]==z[j:j+2]:continue
                n=0
                while z[j+2*n:j+2*n+2]==('G57','G54') and clean(l[j+2*n:j+2*n+2]):n+=1
                if n:counts.append(n)
            for tag,groups in variants.items():
                stars.append(dict(direction=tag,stars=groups[i],counts=string(map(str,counts)),match=int(groups[i] in counts),
                                  uncertain=int(not clean(l)),**location(l)))
    for title,r in [('related',cases),('related-controls',perms),('related-summary',summary),('related-ink',sites),('related-stars',stars)]:
        save(D/(title+'.tsv'),r)
if __name__=='__main__':main()
