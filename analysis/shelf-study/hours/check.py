"""Reproduce the fixed counts. From repository root run python3 analysis/shelf-study/hours/check.py --release"""
import itertools as it
import sys
from pathlib import Path
from collections import defaultdict, Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from corpus import load, ok, read, table, sha, bbox, slug
assert sha(here/'frozen.md') == (here/'frozen.sha256').read_text().split()[0]
release='--release' in sys.argv
rr=[r for r in load(release=release) if 126<=r.s<=134 and r.k in ('ring','label')]
target=('G57','G8','G8','G9')
def distances(r):
    S=list(r.groups)
    words={i:r.strict[j:k] for i,(j,k) in enumerate(S) if (j,k) in r.trial and ok(r,j,k)}
    def dist(i,j):return min(abs(j-i),len(S)-abs(j-i))
    ids=[i for i in words if words[i]==target]
    pairs={tuple(sorted((words[i],words[j]))) for i,j in it.combinations(words,2) if dist(i,j)<=5 and words[i]!=words[j]}
    exact=any(4 in (abs(j-i),len(S)-abs(j-i)) for i,j in it.combinations(ids,2))
    hits=[r.at(*S[i]) for i in ids]
    return pairs,hits,exact,len(S),len(words)
if not release:
    for r in rr:
        if r.k=='ring':
            pairs,hits,exact,total,known=distances(r)
            print(r.id,total,known,len(pairs),[h['first'] for h in hits],exact)
    sys.exit(0)
# identifiers are scan, inclusive ring numbers, rough x interval for labels, and innermost ring
areas=[
('control1',126,15,17,0,3000,17),('control2',126,18,20,3000,5200,20),('control3',126,21,25,5200,7700,25),
('Pisces',127,1,3,0,3945,3),('Aries',128,1,2,0,2979,None),('Aries',129,1,3,0,2793,3),
('Taurus',130,1,3,0,2336,3),('Taurus',130,4,6,2336,4207,6),('Gemini',130,7,9,4207,5986,9),('Cancer',130,10,13,5986,8865,13),
('Leo',131,1,3,0,3537,3),('Virgo',131,4,6,3537,5976,6),('Libra',132,1,3,0,2979,3),('Scorpio',133,1,3,0,2834,3),('Sagittarius',134,1,3,0,2979,3)]
signs=list(dict.fromkeys(x[0] for x in areas))
hours=dict(zip(signs[3:],[10,12,14,16,18,16,14,12,10,8]))
classes={s:min(h,24-h) for s,h in hours.items()}
pairs={k:defaultdict(set) for k in ('inner','rings','labels')}
labels=defaultdict(set)
rings=[];marked=[];pictures=[]
for sign,s,a,b,left,right,inner in areas:
    rows=[r for r in rr if r.s==s]
    lab=[r for r in rows if r.k=='label' and left<=(bbox(r.m)[0]+bbox(r.m)[2])/2<right]
    accepted=[r for r in lab if ok(r,0,len(r.m))]
    labels[sign].update(r.strict for r in accepted)
    pictures.append(dict(sign=sign,scan=s,rings=f'{a}-{b}',inner=inner or 'absent',label_rows=len(lab),certain=len(accepted)))
    for r in rows:
        if r.k!='ring' or not a<=r.n<=b:continue
        p,hits,exact,total,known=distances(r)
        pairs['rings'][sign].update(p)
        if r.n==inner:pairs['inner'][sign].update(p)
        rings.append(dict(sign=sign,scan=s,ring=r.n,inner=int(r.n==inner),groups=total,accepted=known,pairs=len(p),hits=len(hits),four=int(exact),box=','.join(map(str,bbox(r.m)))))
        for h in hits:marked.append(dict(sign=sign,**h))
for s in signs:pairs['labels'][s].update(it.combinations(sorted(labels[s]),2))
table(here/'rings.tsv',rings);table(here/'target.tsv',marked);table(here/'registers.tsv',pictures)
scores=[]
for k,terms in pairs.items():
    for s,t in it.combinations(signs,2):
        hit=terms[s]&terms[t]
        grp=('control' if s not in hours else 'fit' if s in signs[-3:] else 'same' if classes[s]==classes[t] else 'different')
        scores.append(dict(channel=k,sign1=s,sign2=t,comparison=grp,n1=len(terms[s]),n2=len(terms[t]),shared=len(hit),example=' / '.join(map(slug,min(hit))) if hit else ''))
    for c in ('same','different','control'):
        q=[int(x['shared']>0) for x in scores if x['channel']==k and x['comparison']==c and x['sign2'] in hours]
        print(k,c,sum(q),len(q))
    for h in (8,10):
        pool=set.intersection(*(terms[s] for s in hours if classes[s]==h))
        print(k,h,len(pool),len(pool-set.union(*(terms[s] for s in hours if classes[s]!=h))))
table(here/'scores.tsv',scores)
