"""One fixed-length window per initial position. Compare exact and all one-slot relaxations."""
from corpus import *
import gzip
from labels import assigned
out=D/'results'
out.mkdir(exist_ok=True)
queries=read(P/'queries.tsv')
def slots(x,y):return [i+1 for i,(a,b) in enumerate(zip(x,y)) if a!=b or '?' in (a,b)]
def fold(t,g='G3'):return tuple(norm(c) if norm(c)==g else c for c in t)
def mask(t,j):return (j,t[:j]+t[j+1:])
def all_hits(rr):
    for n in sorted(set(len(q['query'].split()) for q in queries)):
        group=[q for q in queries if len(q['query'].split())==n]
        idx=defaultdict(set)
        literals={}
        for q in group:
            t=tuple(q['query'].split())
            literals[q['id']]=t
            for j in range(n):
                if '?' not in t or t[j]=='?':idx[mask(tuple(map(norm,t)),j)].add(q['id'])
        for r in rr:
            for j in range(len(r.m)-n+1):
                k=j+n
                b=r.base[j:k]
                if n==1 and b[0]!='G7':continue
                keys=set()
                for i in range(n):keys.update(idx.get(mask(b,i),()))
                if not keys:continue
                u=r.strict[j:k]
                for key in sorted(keys):
                    t=literals[key]
                    changes=slots(t,u)
                    pooled=slots(tuple(map(norm,t)),b)
                    g3=slots(fold(t),fold(u))
                    assert len(pooled)<=1
                    partial=(j>0 and r.m[j-1][0]==r.m[j][0]) or (k<len(r.m) and r.m[k-1][0]==r.m[k][0])
                    unknown='?' in b
                    status=('unclear-target' if unknown else 'open-query' if '?' in t else 'one-base' if pooled else 'variants' if changes else 'exact')
                    yield dict(id=key,status=status,strict_diff=','.join(map(str,changes)),pool_diff=pooled[0] if pooled else '',g3_only=int(not g3),partial=int(partial),entire=int(j==0 and k==len(r.m)),**r.at(j,k))
def summary(rr):
    hit=defaultdict(list)
    for x in all_hits(rr):hit[x['id']].append(x)
    sums=[];pos=[];selected=[]
    with gzip.open(out/'locations.tsv.gz','wt') as f:
        w=csv.DictWriter(f,fieldnames=next(iter(hit.values()))[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        for q in queries:
            key=q['id'];t=q['query'].split()
            w.writerows(hit[key])
            selected.extend(x for x in hit[key] if x['status'] in ('exact','open-query') or x['kind']=='label' and len(t)>2)
            for sample in ['all','fit','holdout']:
                hs=[x for x in hit[key] if sample=='all' or x['sample']==sample]
                clear=[x for x in hs if not x['tentative'] and x['status']!='unclear-target']
                for scope in ['continuous','trial','group','label']:
                    a=[x for x in clear if scope=='continuous' or (x['kind']=='label' and x['entire'] if scope=='label' else x[scope])]
                    literal=[x for x in a if not x['strict_diff']]
                    sums.append(dict(id=key,sample=sample,scope=scope,exact=len(literal),scans=len(set(x['scan'] for x in literal)),intact=sum(not x['partial'] for x in literal),fold_G3=sum(x['g3_only'] for x in a),fold_all=sum(not x['pool_diff'] for x in a),one_strict=sum(bool(x['strict_diff']) and ',' not in x['strict_diff'] for x in a) if len(t)>1 else '-',one_base=sum(bool(x['pool_diff']) for x in a) if len(t)>1 else '-'))
                if len(t)>1:
                    for j in range(1,len(t)+1):
                        pos.append(dict(id=key,sample=sample,slot=j,strict_extra=sum(x['strict_diff']==str(j) for x in clear),base_extra=sum(x['pool_diff']==j for x in clear),unclear=sum(x['pool_diff']==j and x['status']=='unclear-target' for x in hs),tentative=sum(x['pool_diff']==j and x['tentative'] for x in hs)))
    table(out/'counts.tsv',sums);table(out/'positions.tsv',pos)
    table(out/'examples.tsv',selected)
    print(sum(map(len,hit.values())),'matches')
    return hit
if __name__=='__main__': summary(load(True))

