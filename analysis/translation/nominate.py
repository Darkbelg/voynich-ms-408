"""Choose on two large depictions only. No selection by performance on reserves."""
from corpus import *
def nominate(H):
    for mode in ('index','line','trial'):
        for strict in (True,False):
            a,b=(candidates(H[k],mode,strict) for k in ('H010','H089'))
            shared=a.keys() & b.keys()
            others=Counter()
            for k,v in H.items():
                if k in ('H010','H089','H003','H072','H121','H122','H051','H079','H083','H087','H120'):continue
                others.update(shared & candidates(v,mode,strict).keys())
            for rank,q in enumerate(sorted(shared,key=lambda q:(others[q],-len(q),q)) or [()],1):
                yield dict(mode=mode,strict=int(strict),rank=rank if q else 0,codes=' '.join(q),
                    other_contexts=others[q] if q else '',H010=' / '.join(map(addr,a[q])),H089=' / '.join(map(addr,b[q])))
if __name__=='__main__':
    save('nominations.tsv',nominate(herbal(pages(),plants())))
