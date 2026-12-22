from corpus import *
def test(pp,h):
    contexts={k:h[k] for k in ('H121','H003','H072','H015')}
    contexts.update({f's178_10_{n}':select(pp[178],lambda m:10<=m.seg<=n) for n in (15,19)})
    for r in rows(HERE/'nominations.tsv'):
        q=tuple(r['codes'].split())
        for k,ll in contexts.items():
            strict=r['strict']=='1'
            mode=r['mode']
            hits=candidates(ll,mode,strict).get(q,[])
            anygap=[l[i:i+len(q)] for l in ll for i in range(len(l)-len(q)+1) if q and seq(l[i:i+len(q)],strict)==q]
            yield dict(**r,reserve=k,hits=len(hits),unbounded_including_tentative=len(anygap),
                       all_ink=' / '.join(map(addr,anygap)))
if __name__=='__main__':
    pp=pages()
    h=herbal(pp,plants())
    save('reserve.tsv',test(pp,h))
    for k in ['H010','H089','H121','H003','H072','H122']:
        print(k,sum(map(len,h[k])))
        for l in h[k]:
            if any(m.ink in (13009016,88008007) for m in l):
                for mm in units([l]): print(addr(mm),boxes(mm),seq(mm))
