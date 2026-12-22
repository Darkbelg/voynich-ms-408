"""Exploratory checks conditional on inspecting the frequency table. Not preregistered."""
from search import c,ROOT,OUT,SOURCES,TARGETS,EXTRA,save,corpus
from collections import Counter,defaultdict
from functools import lru_cache
import itertools

@lru_cache(None)
def permutation(counts,last=0):
    # Four classes (no edge, left piece, right piece, both).
    # At every step sample a remaining run uniformly without replacement.
    n=sum(counts)
    if n==0:return (1.,)
    probs=Counter()
    for kind,x in enumerate(counts):
        if x==0:continue
        nxt=list(counts)
        nxt[kind]-=1
        add=int(bool(last and kind&2))
        for t,p in enumerate(permutation(tuple(nxt),kind&1)):
            probs[t+add]+=p*x/n
    return tuple(probs.get(i,0.) for i in range(max(probs)+1))

def convolve(a,b):
    out=[0.]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    assert abs(sum(out)-1)<1e-8
    return out

def probe(ll,edge):
    stats=Counter()
    pmf=[1.]
    for l in ll:
        types=[]
        for run in c.units([l],'index'):
            end,start=run[-2:],run[:2]
            left=int(c.seq(end)==edge[:2] and all(m.certain for m in end))
            right=int(c.seq(start)==edge[2:] and all(m.certain for m in start))
            types.append(left+2*right)
        count=tuple(types.count(t) for t in range(4))
        stats.update(left=count[1]+count[3],right=count[2]+count[3],runs=len(types))
        stats['observed']+=sum(bool(a&1 and b&2) for a,b in zip(types,types[1:]))
        if (count[1]+count[3])*(count[2]+count[3])>0:
            pmf=convolve(pmf,permutation(count))
    return stats,pmf

def main():
    _,pages,records=corpus()
    controls=defaultdict(list)
    for r in c.rows(OUT/'controls.tsv'):
        if int(r['rank'])<=24:controls[r['target']].append(r['control'])
    freqs={r['id']:int(r['documents']) for r in c.rows(OUT/'candidates.tsv') if r['mode']=='strict'}
    counts=defaultdict(Counter)
    for r in c.rows(OUT/'occurrences.tsv'):
        if r['record']:counts[r['record']][r['id']]+=1
    # Compare max repeated coverage over every pair of three pages and every candidate.
    def score(picks):
        return max((sorted(counts[k][q] for k in picks)[1],-freqs[q]) for q in freqs)
    obs=score(TARGETS)
    null=Counter(score(p) for p in itertools.product(*(controls[t] for t in TARGETS)) if len(set(p))==3)
    print('observed',obs,'upper tail',sum(n for s,n in null.items() if s>=obs),'/',sum(null.values()))
    save('repeat.tsv','repetitions documents triples at_least_observed',[(s[0],-s[1],v,int(s>=obs)) for s,v in sorted(null.items(),reverse=True)])
    edge=tuple(next(r['G'] for r in c.rows(OUT/'candidates.tsv') if r['id']=='1.013').split())
    samples={k:probe(ll,edge) for k,ll in pages.items()}
    for k,(stats,pmf) in samples.items(): assert stats['observed']==counts[k]['1.013'],k
    result=[]
    for group,keys in [('three poppies',TARGETS),('two matching poppies',('H089','H121')),('sources',SOURCES),('herbal',list(k for k in pages if k!=EXTRA))]+[(k,[k]) for k in pages]:
        stats=Counter();pmf=[1.]
        for k in keys:
            x,y=samples[k]
            stats.update(x)
            pmf=convolve(pmf,y)
        n=stats['observed']
        result.append([group,stats['runs'],stats['left'],stats['right'],n,round(sum(i*p for i,p in enumerate(pmf)),4),round(sum(pmf[n:]),8)])
    save('edges.tsv','record runs end_left start_right observed expected upper_tail',result)
if __name__=='__main__':main()
