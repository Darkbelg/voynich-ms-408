"""What does an edge-sensitive comparison actually let us read?"""
from corpus import *
from pairs import selector
from random import Random
def reduce_end(q):
    return q[:-1] if len(q)>=4 and q[-1]=='G75' and q[-2] in ('G63','G54') else q
def main():
    pp=pages()
    h={k:v for k,v in herbal(pp,plants()).items() if k not in ('H051','H079','H083','H087','H120')}
    near=selector(h)
    plan={r['drawing']:r['target'] for r in rows(HERE/'hook.tsv') if '-' not in r['drawing']}
    assert len(plan)==87
    idx={m.ink:m for ll in pp.values() for l in ll for m in l}
    labels={r['id']:[idx[int(x)] for x in r['ink'].split()] for r in rows(HERE/'labels/register.tsv') if
          r['status']=='clear' and r['ink'] and not r['tentative'] and '?' not in r['codes']}
    assert set(plan)<=set(labels)
    out=[];summary=[]
    for mode in ('index','trial'):
        for strict in (True,False):
            as_is=defaultdict(set)
            changed=defaultdict(set)
            positions=defaultdict(list)
            for k,ll in h.items():
                for l in ll:
                    if not l or l[0].kind!='line': continue
                    for u in units([l],mode):
                        if len(u)<3 or not all(m.certain for m in u):continue
                        q=seq(u,strict)
                        alt=reduce_end(q) if u[-1] is l[-1] else q
                        as_is[q].add(k)
                        changed[alt].add(k)
                        positions[alt,k].append(u)
            sources={k:seq(u,strict) for k,u in labels.items()}
            gains={}
            def at_end(k):
                return labels[k][-1] is next(l[-1] for l in pp[labels[k][0].scan] if labels[k][-1] in l)
            for k,t in plan.items():
                q=sources[k]
                short=reduce_end(q) if at_end(k) else q
                gains[k]=changed[short]-as_is[q]
                rivals=[x for x,v in sources.items() if x!=k and (v==short or reduce_end(v)==short and at_end(x))]
                out.append(dict(mode=mode,strict=int(strict),source=k,target=t,caption=' '.join(q),test=' '.join(short),
                    rivals=' '.join(sorted(rivals)),ordinary=int(t in as_is[q]),new=int(t in gains[k]),alternatives=len(gains[k]),
                    all_new=' '.join(sorted(gains[k])),target_ink=' / '.join(map(addr,positions[short,t]))))
            for subset in ('all','other'):
                rng=Random(940875)
                ss={k:v for k,v in gains.items() if subset=='all' or k not in ('F068','F073','F076','F081')}
                targets=sorted({plan[k] for k,v in ss.items() if v})
                hits=[k for k,v in ss.items() if plan[k] in v]
                ge=total=0
                for _ in range(9999):
                    trial={p:rng.choice([p]+near[p][:30]) for p in targets}
                    n=sum(trial[plan[k]] in v for k,v in ss.items() if v)
                    ge+=n>=len(hits);total+=n
                summary.append(dict(mode=mode,strict=int(strict),subset=subset,total=len(ss),gain=len(hits),
                                    examples=' '.join(hits),mean=total/9999,ge=ge,draws=9999))
    save('edge-labels.tsv',out)
    save('edge-label-tests.tsv',summary)
if __name__=='__main__':main()
