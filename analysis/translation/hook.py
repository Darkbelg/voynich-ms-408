"""An edit inside a continuous line. Test how often a sole near hit names a picture partner."""
from corpus import *
from random import Random
from itertools import product
from pairs import selector

def run(pp,h):
    controls={k:v for k,v in h.items() if k not in ('H051','H079','H083','H087','H120')}
    captions={r['id']:tuple(r['codes'].split()) for r in rows(HERE/'labels/register.tsv') if r['status']=='clear'}
    chosen={r['id']:r['target'] for r in rows(HERE/'labels/large.tsv') if r['id'] in captions and
            r['search']=='known' and r['grade'] in ('strong','partial') and r['face_has_positions']=='1'}
    books={k:captions[k] for k in chosen}
    # Independent first readings led to one specific alternative. Keep all other toggles as sensitivity.
    choices={f"F212-{i}{j}{k}":('G3',)+('G296',)*i+('G87' if j==0 else 'G57','G54','G64','G57','G63','G87' if k==0 else 'G9','G64')
             for i,j,k in product(range(2),repeat=3)}
    alphabet=sorted({m.base for ll in h.values() for l in ll for m in l if m.certain})
    index=defaultdict(set)
    for k,ll in controls.items():
        for l in ll:
            for i in range(len(l)):
                for n in range(1,min(16,len(l)-i)+1):
                    if not l[i+n-1].certain:break
                    index[seq(l[i:i+n],False)].add(k)
    remap={k:next(a for a in controls if controls[a] is v) for k,v in h.items()}
    plan=[]
    hit={}
    for k,q in {**books,**choices}.items():
        assert 1<len(q)<16 and '?' not in q
        f=remap[chosen[k.split('-')[0]]]
        near={q}
        for j in range(len(q)+1):
            if j<len(q):near.add(q[:j]+q[j+1:])
            for g in alphabet:
                near.add(q[:j]+(g,)+q[j:])
                if j<len(q):near.add(q[:j]+(g,)+q[j+1:])
        hh=hit[k]=set().union(*(index.get(t,()) for t in near))
        plan.append(dict(drawing=k,q=' '.join(q),target=f,locations=len(q),exact=len(index[q]),within_one=len(hh),predicted=int(f in hh),
                         contexts=' '.join(sorted(hh))))
    save('hook.tsv',plan)
    order=selector(controls)
    rng=Random(408)
    variants={'book':hit['F212'],'eight':hit['F212-000'],'any':set.union(*(hit[k] for k in choices))}
    result=[]
    for mode,repl in variants.items():
        matches={k:(repl if k=='F212' else hit[k]) for k in books}
        for minimum in (3,7):
            cases=[(k,remap[chosen[k]]) for k,d in matches.items() if 0<len(d)<=max(1,len(repl)) and len(books[k])>=minimum]
            observed=[k for k,f in cases if f in matches[k]]
            # Draw a new destination within each neighbourhood (includes target itself).
            # All captions aimed at the same face share a draw in each replicate.
            targets=sorted(set(f for k,f in cases))
            count=total=0
            for _ in range(9999):
                mapping={f:rng.choice([f]+order[f][:30]) for f in targets}
                n=sum(mapping[f] in matches[k] for k,f in cases)
                count+=n>=1
                total+=n
            result.append(dict(mode=mode,min_book_length=minimum,selected=len(books),eligible=len(cases),max_faces=max(1,len(repl)),
                               observed=' '.join(observed),with_one=count,total=9999,mean=total/9999))
    save('hook-controls.tsv',result)
if __name__=='__main__':
    pp=pages()
    run(pp,herbal(pp,plants()))
