"""Fit only to circular bands. No non-zodiac queries."""
from pathlib import Path
import math,csv,itertools as it, collections as co
d=Path(__file__).resolve().parent
def read(name):
    with open(d/name) as f:yield from csv.DictReader(f,delimiter='\t')
def save(name,rows):
    with open(d/name,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');out.writeheader();out.writerows(rows)
targets=dict(bath=('Aries','Sagittarius'),grow=('Taurus','Virgo'),travel=('Cancer','Pisces'),potion=('Cancer','Leo'),nails=('Gemini','Pisces'))
bands=co.defaultdict(list)
for r in read('../centres/rings.tsv'):bands[r['folio'],r['band']].append(r)
panels={r['folio']:r['sign'] for rs in bands.values() for r in rs}
labels=['Aries','Taurus']+sorted(set(panels.values())-{'Aries','Taurus'})
def census(strict=False,size=1):
    m=co.defaultdict(lambda:co.defaultdict(list))
    for group in bands.values():
        for j,r in enumerate(group):
            span=(group*2)[j:j+size]
            if any(w['known']!='1' or strict and 'possible' in w['gaps'] for w in span):continue
            key=' '.join(w['signs'] for w in span)
            if len(key.replace(' ',''))<2:continue
            m[key][r['sign']].append(r)
    return m
def shared(m,both):
    def rank(k):
        n=len({r['folio'] for t in both for r in m[k][t]})
        return len(m[k]),-n,-len(k),k
    return sorted((k for k in m if all(t in m[k] for t in both)),key=rank)
def baseline(m):
    score={(i,j):sum(set(s)=={a,b} for s in m.values()) for i,a in enumerate(labels) for j,b in enumerate(labels) if i!=j}
    ids=[(labels.index(a),labels.index(b)) for a,b in targets.values()]
    results=co.Counter()
    for template in it.permutations([0,1]):
        for rest in it.permutations(range(2,10)):
            p=template+rest
            results[sum(score[p[i],p[j]] for i,j in ids)]+=1
    val=sum(score[i,j] for i,j in ids)
    total=sum(results.values())
    return dict(observed=val,expected=f'{sum(i*k for i,k in results.items())/total:.4f}',equal_or_higher=sum(k for i,k in results.items() if i>=val),total=total,distribution=' '.join(f'{i}={results[i]}' for i in sorted(results)))
if __name__=='__main__':
    tests=[];choices=[];summ=[]
    for strict,size in it.product([False,True],[1,2]):
        m=census(strict,size)
        t=dict(strict=int(strict),length=size,distinct=len(m),**baseline(m));tests.append(t);print(t)
        for act,both in targets.items():
            group=shared(m,both)
            r=dict(test=act,strict=int(strict),length=size,paired=len(group),exclusive_count=sum(len(m[k])==2 for k in group),forms=' | '.join(k for k in group if len(m[k])==2))
            summ.append(r)
            if not strict and size==1:
                k=group[0] if group else ''
                q=dict(test=act,form=k,targets=' '.join(both),signs=' '.join(m[k]),sites=' '.join(w['run'] for vals in m[k].values() for w in vals))
                choices.append(q);print(r,q)
    m=census()
    pos=set('Pisces Aries Taurus Cancer'.split())
    def score(k):
        present=set(m[k])
        return (4*('Gemini' in present)-len(present&pos),-len({r['folio'] for s in pos for r in m[k].get(s,[])}),-len(k),k)
    ks=sorted((k for k in m if set(m[k])&pos),key=score)
    k=ks[0]
    print('favourable',[(w,score(w)[:3]) for w in ks[:7]])
    choices.append(dict(test='favourable',form=k,targets='Virgo Sagittarius',signs=' '.join(m[k]),sites=' '.join(w['run'] for vals in m[k].values() for w in vals)))
    save('candidates.tsv',choices); save('permutation.tsv',tests); save('shared.tsv',summ)
