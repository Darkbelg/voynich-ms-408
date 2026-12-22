"""Exploratory confirmation checks after the release. Uses the same sign assignments."""
from calendar_sets import *
from itertools import combinations

assert sha(HERE/'followup.md')==(HERE/'followup.sha256').read_text().split()[0]
n15=('G63','G57','G63')
def adjacent(r,i,j):
    groups=list(r.groups)
    n=groups.index((i,j))
    out={}
    for side,step in (('prev',-1),('next',1)):
        k,l=groups[(n+step)%len(groups)]
        out[side]=slug(r.strict[k:l])
        out[side+'_id']=r.groups[k,l]
        out[side+'_ok']=int(ok(r,k,l))
    return out

def compare_variants(d):
    # For each possible shared start/end and length, collect independent sign masks.
    patterns=defaultdict(list)
    for t,rr in d.items():
        labels=frozenset(r.sign for r,i,j in rr)
        if not (2<=len(labels & train)<=4 and 1<=len(labels-train)<=3):continue
        for side in ('begin','end'):
            patterns[side,t[:-1] if side=='begin' else t[1:]].append((labels,t))
    lengths=defaultdict(int)
    real={a|b:n for n,(a,b) in spec.items()}
    matches=[]
    for (side,bare),pairs in patterns.items():
        for (u,t),(v,s) in combinations(pairs,2):
            if u==v:continue
            key=frozenset((u,v))
            lengths[key]=max(lengths[key],len(t))
            if u in real and v in real:
                matches.append(dict(shared=side,width=len(t),a=real[u],x=slug(t),b=real[v],y=slug(s)))
    table(HERE/'related.tsv',matches)
    def score(sub):
        masks=[frozenset(sub[s] for s in a|b) for a,b in spec.values()]
        scores=[lengths.get(frozenset((a,b)),0) for a,b in combinations(masks,2)]
        return sum(score>0 for score in scores),max(scores)
    obs=score(dict(zip(order,order)))
    counts=Counter(score(s) for s in shifts())
    table(HERE/'related-null.tsv',(dict(pairs=a,longest=b,count=v,observed_pairs=obs[0],observed_length=obs[1]) for (a,b),v in sorted(counts.items())))
    print('Related pairs, observed',obs,'upper tails',sum(n for (a,b),n in counts.items() if a>=obs[0]),sum(n for (a,b),n in counts.items() if b>=obs[1]))

def face_test(book):
    faces={int(d['run']):d['group'] for d in read(A/'grounding/lunar-actions/moon.tsv') if d['group'][:4] in ('cres','tuft')}
    moons=[tuple(d['codes'].split()) for d in read(HERE/'candidates.tsv') if d['mode']=='window' and d['reading']=='Moon' and d['correct']=='1']
    rows=[]
    for r in book:
        if r.s!=123:continue
        for (i,j),w in r.groups.items():
            if w not in faces:continue
            # The face writing has short runs. Use every eligible subspan, even when it cuts an ink location.
            t=r.strict[i:j]
            hits=[slug(m) for m in moons if any(t[k:k+len(m)]==m and ok(r,i+k,i+k+len(m)) for k in range(len(t)-len(m)+1))]
            rows.append(dict(face=faces[w],word=w,ink=' '.join(str(m[0]) for m in r.m[i:j]),box=','.join(map(str,bbox(r.m[i:j]))),
                        codes=slug(t),tentative=int(any(m[4] for m in r.m[i:j])),matches=' / '.join(hits)))
    assert len(rows)==len(faces)==26
    table(HERE/'faces.tsv',rows)
    print('faces with a hit',sum(bool(d['matches']) for d in rows))

def outside(book):
    rows=[]
    for r in book:
        for i,j in r.groups:
            if r.strict[i:j]==n15 and ok(r,i,j):
                rows.append(dict(scan=r.s,domain=r.d,kind=r.k,row=r.n,word=r.groups[i,j],ink=' '.join(str(m[0]) for m in r.m[i:j]),
                             box=','.join(map(str,bbox(r.m[i:j]))),trial=int((i,j) in r.trial)))
    table(HERE/'elsewhere.tsv',rows)
    print('all such runs',Counter(row['domain'] for row in rows))
    return {row['scan'] for row in rows}

if __name__=='__main__':
    rings,words,loc=load_rings()
    occ=collect(rings,words,range(3,7))
    rows=[dict(**evidence((r,i,j),words,loc),**adjacent(r,i,j)) for r,i,j in occ['whole'][n15]]
    table(HERE/'units.tsv',rows)
    compare_variants(occ['window'])
    allrows=load(True)
    face_test(allrows)
    scans=outside(allrows)
    existing=read(HERE/'sources.tsv')
    other=[]
    for d in read(A.parent/'index.csv',','):
        n=int(d['order'])
        if n in (scans|{123})-set(range(127,135)):
            assert sha(A.parent/d['file'])==d['sha256']
            other.append(dict(path='../../../'+d['file'],source=d['yale_original_url'],institution='Yale University Library',
                    version=d['image_id'],retrieval='unknown',sha256=d['sha256']))
    table(HERE/'more-sources.tsv',other)
