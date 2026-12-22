"""Did one herbal text reuse three different labels from the same shelf? Post selection."""
from corpus import *
from random import Random
from itertools import combinations
def main():
    pp=pages()
    h={k:v for k,v in herbal(pp,plants()).items() if k not in ('H051','H079','H083','H087','H120')}
    idx={m.ink:m for ll in pp.values() for l in ll for m in l}
    labels={r['id']:[idx[int(x)] for x in r['ink'].split()] for r in rows(HERE/'labels/register.tsv') if
          r['status']=='clear' and r['ink'] and not r['tentative'] and '?' not in r['codes']}
    groups={r['vessel']:[k for k in r['drawings'].split() if k in labels] for r in rows(HERE/'vessels/vessels.tsv')}
    assert len(set(k for g in groups.values() for k in g))==sum(map(len,groups.values()))
    rng=Random(40877)
    results=[]; comparisons=[]
    for strict in (True,False):
        hwords={k:candidates(ll,'index',strict) for k,ll in h.items()}
        for n in (3,4):
            q={k:seq(v,strict) for k,v in labels.items() if len(v)>=n}
            hit={k:{p for p,v in hwords.items() if t in v} for k,t in q.items()}
            g={v:[x for x in kk if x in q] for v,kk in groups.items()}
            for v,kk in g.items():
                for p in hwords:
                    selected={q[x]:[y for y in kk if q[x]==q[y]] for x in kk if p in hit[x]}
                    if not selected:continue
                    mm={'+'.join(x):hwords[p][t] for t,x in selected.items()}
                    sort=sorted(mm,key=lambda x:(mm[x][0][0].line,mm[x][0][0].word))
                    results.append(dict(strict=int(strict),minimum=n,vessel=v,herbal=p,eligible=len(kk),matches=len(mm),
                        drawings=' '.join(mm),first_order=' '.join(sort),all_ink=' | '.join(k+' '+' / '.join(map(addr,mm[k])) for k in mm)))
            def measure(g):
                high=cnt=0
                for v,kk in g.items():
                    table=Counter(p for x in {q[k]:k for k in kk}.values() for p in hit[x])
                    high=max(high,max(table.values(),default=0))
                    cnt+=sum(z>=3 for z in table.values())
                return high,cnt
            m,c=measure(g)
            pools=defaultdict(list)
            for v,kk in g.items():
                for x in kk:pools[labels[x][0].scan].append(x)
            maxima=[]; totals=[]; local=[]; fixed=[]
            for _ in range(9999):
                move={x:y for items in pools.values() for x,y in zip(items,rng.sample(items,len(items)))}
                fake={v:[move[x] for x in kk] for v,kk in g.items()}
                a,b=measure(fake)
                maxima.append(a);totals.append(b)
                local.append(len({q[x] for x in fake['V20'] if 'H089' in hit[x]}))
                if 'F083' in fake['V20']:fixed.append(local[-1])
            z=len({q[x] for x in g['V20'] if 'H089' in hit[x]})
            comparisons.append(dict(strict=int(strict),minimum=n,labels=sum(map(len,g.values())),shelves=sum(bool(v) for v in g.values()),
                peak=m,three_or_more=c,shuffles=len(totals),as_high=sum(x>=m for x in maxima),as_many_triples=sum(x>=c for x in totals),
                local=z,local_ge=sum(x>=z for x in local),given_83=len(fixed),as_many_given_83=sum(x>=z for x in fixed)))
    save('shelves.tsv',results)
    save('shelf-tests.tsv',comparisons)
if __name__=='__main__':main()
