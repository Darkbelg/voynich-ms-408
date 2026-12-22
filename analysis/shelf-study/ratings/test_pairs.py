"""Exploratory tests on released readings, run from anywhere with Python 3."""
from pathlib import Path
import sys
from itertools import product, combinations

OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent))
from corpus import load, table, slug, bbox, raw, sha
from collections import defaultdict, Counter

order='Pisces Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius'.split()

def emblem(r):
    if r.s==130:
        return ['Taurus','Gemini','Cancer'][int(r.n>6)+int(r.n>9)]
    if r.s==131:return 'Virgo' if r.n>3 else 'Leo'
    return {127:'Pisces',128:'Aries',129:'Aries',132:'Libra',133:'Scorpio',134:'Sagittarius'}[r.s]

def marks(r,j,n):
    return (r.m+r.m)[j:j+n]

def location(r,j,n):
    m=marks(r,j,n)
    return dict(scan=r.s,row=r.n,offset=j,first=m[0][0],part=m[0][3],last=m[-1][0],lastpart=m[-1][3],
                wrap=int(j+n>len(r.m)),box=','.join(map(str,bbox(m))),actual=slug((r.strict+r.strict)[j:j+n]),
                tentative=int(any(x[4] for x in m)))

def cuts(r,j,lengths,c):
    for n in lengths:
        if (j,j+n) not in c:return False
        j=(j+n)%len(r.m)
    return True

def key(r,strict):
    return tuple(g if g!='?' and not m[4] else '?' for m,g in zip(r.m,r.strict if strict else r.base))

def sequences(rings,n,strict):
    for r in rings:
        b=key(r,strict)
        for j in range(len(b)):
            s=(b+b)[j:j+n]
            if s.count('?')<=1:yield r,j,s

def swaps(rings,strict):
    # Compare inter-emblem windows only. Group the first by two halves.
    # A match with <=1 different position must share at least one half.
    result=[]
    for n in range(8,17):
        wins=list(sequences(rings,n,strict))
        lft,rgt=defaultdict(list),defaultdict(list)
        h=n//2
        for r,j,s in wins:
            lft[s[:h]].append((r,j,s))
            rgt[s[h:]].append((r,j,s))
        for a,x,b,y in product(range(2,6),range(1,4),range(2,6),range(1,4)):
            if a+x+b+y!=n:continue
            for t,k,f in wins:
                # second surface A Y B X converted into A X B Y
                p,q,w,z=f[:a],f[a+y+b:],f[a+y:a+y+b],f[a:a+y]
                if len({p,q,w,z})<4:continue
                g=p+q+w+z
                for r,j,s in lft.get(g[:h],[])+rgt.get(g[h:],[]):
                    if order.index(emblem(r))>=order.index(emblem(t)):continue
                    if s==g: # both halves matched, emit once
                        if '?' in s:continue
                    elif sum(i!=v for i,v in zip(s,g))>1:continue
                    if s.count('?')+g.count('?')>1:continue
                    if len({s[:a],s[a:a+x],s[a+x:a+x+b],s[a+x+b:]})<4:continue
                    result.append((r,j,t,k,(a,x,b,y),s,g))
    return list(dict.fromkeys(result))

def outcomes(res):
    for r,j,t,k,L,s,g in res:
        a,x,b,y=L
        def bounded(a1,a2):return int(cuts(r,j,L,a1) and cuts(t,k,(a,y,b,x),a2))
        def joined(a1,a2):
            return int(cuts(r,j,(a+x,b+y),a1) and cuts(t,k,(a+y,b+x),a2))
        d=dict(fused_groups=joined(r.groups,t.groups),fused_trial=joined(r.trial,t.trial),left=emblem(r),right=emblem(t),length=len(s),lengths=','.join(map(str,L)),
               error='exact' if s==g else 'open' if '?' in s+g else 'replacement',
               groups=bounded(r.groups,t.groups),trial=bounded(r.trial,t.trial))
        for prefix,row,start in [('left_',r,j),('right_',t,k)]:
            d.update({prefix+u:v for u,v in location(row,start,len(s)).items()})
        yield d

def summary(rows,strict):
    for a,b in combinations(order,2):
        data=[d for d in rows if (d['left'],d['right'])==(a,b)]
        for seg in ('groups','trial','fused_groups','fused_trial','continuous'):
            sub=[d for d in data if seg=='continuous' or d[seg]]
            def count(typ):
                return len({(d['left_first'],d['left_part'],d['right_first'],d['right_part']) for d in sub if typ=='any' or d['error']==typ})
            yield dict(left=a,right=b,reading='variants' if strict else 'base',cut=seg,
                       **{k:count(k) for k in ('exact','open','replacement','any')},
                       longest=max([d['length'] for d in sub],default=0))

def main():
    rr=load(True)
    rings=[r for r in rr if r.d=='zodiac' and r.k=='ring']
    table(OUT/'rings.tsv',[dict(emblem=emblem(r),scan=r.s,row=r.n,box=','.join(map(str,bbox(r.m))),
          positions=len(r.m),open=r.base.count('?'),tentative=sum(bool(m[4]) for m in r.m),
          groups=len(r.groups),trial=len(r.trial)) for r in rings])
    totals=[]
    for strict in (True,False):
        hits=swaps(rings,strict)
        rows=list(outcomes(hits))
        totals.extend(summary(rows,strict))
        # For each target hit require the Cancer tag to repeat Scorpio,
        # allowing one additional mismatched position in Cancer.
        for hit,row in zip(hits,rows):
            r,j,t,k,L,s,g=hit
            if row['left']!='Scorpio':continue
            entries=[]
            for u,v,m in sequences([u for u in rings if emblem(u)=='Cancer'],len(s),strict):
                misses=sum(x!=y or x=='?' for x,y in zip(m,s))
                entries.append((misses,u.n,v))
            row['Cancer_min_mismatches']=min(entries)[0]
            row['Cancer_within_one']=sum(a<=1 for a,_,_ in entries)
        for row in rows:
            row.setdefault('Cancer_min_mismatches','')
            row.setdefault('Cancer_within_one','')
        print(len(hits),[d for d in totals[-5:]])
        table(OUT/('swaps-variants.tsv' if strict else 'swaps-base.tsv'),rows)
    table(OUT/'summary.tsv',totals)
    print(sha(raw))

if __name__=='__main__':main()
