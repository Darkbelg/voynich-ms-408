"""More general than a reversal. Two categories, pooled small suffix set."""
from itertools import combinations
from test_pairs import OUT, load, table, key, location, order, emblem, defaultdict, slug

def frames(rings,strict,seg):
    pairs=defaultdict(list)
    for r in rings:
        units=sorted(getattr(r,seg))
        words=key(r,strict)
        for i,(j,k) in enumerate(units):
            s,t=units[(i+1)%len(units)]
            if k%len(words)!=s:continue
            u,v=words[j:k],words[s:t]
            if len(u+v)<8 or '?' in u+v:continue
            for a in range(2,6):
                for b in range(2,6):
                    if not (1<=len(u)-a<=3 and 1<=len(v)-b<=3):continue
                    p,q,x,y=u[:a],v[:b],u[a:],v[b:]
                    if p==q or {p,q}&{x,y}:continue
                    pairs[p,q].append((emblem(r),x,y,r,j,len(u+v)))
    return pairs

def run():
    rings=[r for r in load(True) if r.d=='zodiac' and r.k=='ring']
    out=[]
    totals=[]
    for strict in (True,False):
        for seg in ('groups','trial'):
            pairs=frames(rings,strict,seg)
            counts=dict(mode='variants' if strict else 'base',cut=seg)
            counts['distinct_frames']=len(pairs)
            counts['frames_on_three']=sum(len(set(i[0] for i in v))>=3 for v in pairs.values())
            counts['qualifying_triples']=0
            counts['Cancer_Scorpio_Sagittarius']=0
            for (p,q),cases in pairs.items():
                for combo in combinations(cases,3):
                    signs={c[0] for c in combo}
                    if len(signs)!=3:continue
                    left={c[1] for c in combo}
                    right={c[2] for c in combo}
                    if min(len(left),len(right))<2 or len(left|right)>3:continue
                    counts['qualifying_triples']+=1
                    counts['Cancer_Scorpio_Sagittarius']+=signs=={'Cancer','Scorpio','Sagittarius'}
                    for name,x,y,r,j,n in combo:
                        out.append(dict(mode=counts['mode'],cut=seg,triple=counts['qualifying_triples'],
                              name=name,stem1=slug(p),stem2=slug(q),value1=slug(x),value2=slug(y),**location(r,j,n)))
            totals.append(counts)
    table(OUT/'frames.tsv',totals)
    if out:table(OUT/'triples.tsv',out)

if __name__=='__main__':run()
