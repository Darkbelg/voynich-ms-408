"""Cross-plant historical tags. Corpus-level associations, not medical equivalence."""
from corpus import *
from math import comb
from functools import lru_cache

rival={(1,3),(1,6),(1,7),(1,94),(2,14),(3,20)}
opposed=[('hot','cold'),('dry','moist'),('bring on menstruation','stop menstruation'),
         ('increase semen','decrease semen'),('stop bleeding','bring on bleeding'),
         ('bind bowels','loosen bowels'),('promote conception','prevent conception')]
goal=(ROOT/'VOYNICH-TRANSLATION-GOAL.md').read_text().split('## 6.')[1].split('## 7.')[0]
terms=[s.lower() for s in re.findall(r'^- (.+)\.$',goal,re.M)]+"""pain|purge|urination|cough|womb|leaf|root|flower|seed|fruit|herb|stalk|branch|bark|bulb|juice|powder|extract|water|wine|oil|honey|vinegar|milk|ointment|distil|boil|mix|store|take|day|night|month|half|equal parts|ounce|pound|handful|spoonful|cup|week|hour|bath|bloodletting""".split('|')
def evidence():
    for i in range(1,6):
        for n,r in enumerate(rows(HERE/f'history{i}/evidence.tsv'),2):
            yield dict(ref=f'{i}.{n}',source=f'history{i}/evidence.tsv#L{n}',
                       use='comparison' if (i,n) in rival else 'tagged' if r['properties'] else 'untagged',**r)

def matrix(ev):
    groups=defaultdict(set)
    opposites={a:b for x,y in opposed for a,b in [(x,y),(y,x)]}
    for r in ev:
        if r['use']!='tagged':continue
        for t in r['properties'].split('|'): groups[t.strip().lower()].add(int(r['plant']))
    for t in sorted(set(terms)|set(groups)|set(opposites)):
        a=groups[t]
        b=groups.get(opposites.get(t),set())
        yield dict(property=t,opposite=opposites.get(t,''),**{str(i):('both' if i in b else 'attested') if i in a
                   else 'opposite' if i in b else 'unknown' for i in range(1,72)})

@lru_cache(None)
def prob(params,observed):
    # Condition on fixed totals in each stratum. Exact upper tail by convolution.
    dist=Counter({0:1.})
    for n,a,b in params:
        prev=dist
        dist=Counter()
        for i in range(max(0,a+b-n),min(a,b)+1):
            p=comb(a,i)*comb(n-a,b-i)/comb(n,b)
            for k,v in prev.items(): dist[k+i]+=p*v
    return min(1,sum(v for k,v in dist.items() if k>=observed))
def screen(h,dr,mat):
    # Compare named, single-drawing text contexts only. Precedence to the main register.
    named={r['plant']:k for k,r in dr.items() if k in h and 'plant' in r and
           int(r['scan']) not in {53,80,83,86,160} and k not in
           {'H037','H009','H010','H112','H121','H040','H091','H122'}}
    ids=set(named)
    count={i:Counter(m.base for l in h[k] for m in l) for i,k in named.items()}
    size={i:sum(c.values()) for i,c in count.items()}
    # Two equal-sized length groups, subdivided by frequency of triangular heads.
    strata=[]
    ordered=sorted(ids,key=lambda i:(size[i],i))
    for half in (ordered[:len(ids)//2],ordered[len(ids)//2:]):
        sub=sorted(half,key=lambda i:(count[i]['G1']/size[i],i))
        strata.extend([set(sub[:len(sub)//2]),set(sub[len(sub)//2:])])
    save('strata.tsv',[dict(plant=i,id=named[i],locations=size[i],heads=count[i]['G1'],stratum=j)
                       for j,s in enumerate(strata) for i in sorted(s)])
    result=[]
    tests=0
    for mode in ('index','trial','line'):
        for strict in (True,False):
            forms=defaultdict(set)
            for i,k in named.items():
                for q in candidates(h[k],mode,strict):
                    forms[q].add(i)
            forms={q:v for q,v in forms.items() if 3<=len(v)<=len(ids)-3}
            for r in mat:
                a={i for i in ids if r[str(i)] in ('attested','both')}
                if len(a)<3 or len(ids)-len(a)<3:continue
                tests+=len(forms)
                scores=[]
                for q,v in forms.items():
                    n=len(a&v)
                    if n>=2:
                        params=tuple((len(s),len(s&a),len(s&v)) for s in strata)
                        scores.append((prob(params,n),-n,-len(q),q))
                if not scores:continue
                p,minus_n,_,q=min(scores)
                v=forms[q]
                def names(group):return ' '.join(sorted(named[i] for i in group))
                result.append(dict(property=r['property'],mode=mode,strict=int(strict),codes=' '.join(q),
                    hits=-minus_n,documented=len(a),other_hits=len(v-a),others=len(ids-a),
                    same=names(a&v),different=names(v-a),absent=names(a-v),tail=p))
    for row in result:
        row.update(comparisons=tests,bonferroni=min(1,tests*row['tail']))
    save('associations.tsv',sorted(result,key=lambda r:r['tail']))

if __name__=='__main__':
    ev=list(evidence())
    assert set(int(x['plant']) for x in ev)==set(range(1,72))
    save('history.tsv',ev)
    mat=list(matrix(ev))
    save('properties.tsv',mat)
    dr=plants()
    screen(herbal(pages(),dr),dr,mat)
