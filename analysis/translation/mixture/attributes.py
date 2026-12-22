"""Visible colour and historical indications for the two outer expressions."""
from juice import *
def run():
    pp=pages()
    d=plants();h=herbal(pp,d)
    training={r['id']:(r['plant'],r['stratum']) for r in rows(HERE/'strata.tsv') if r['plant']!='8'}
    reserve={k:(str(d[k]['plant']),'all') for k in ('H009','H037','H040','H091','H122')}
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    alias={'H051':'H050','H079':'H078','H083':'H082','H087':'H086','H120':'H119'}
    ring=('G87','G3a','G13.2')
    records=[];scores=[]
    for mode in ('index','trial'):
        occ={k:Counter(seq(u) for u in units(h[k],mode) if all(m.certain for m in u) and u[0].kind=='line') for k in h_context()}
        for name,qs in [('cups',[Y]),('ring',[ring]),('ring_plus',[ring,('G1',)+ring])]:
            def evaluate(key,tag,eligible):
                table=[]
                for k,grade,group in eligible:
                    present=sum(occ[k][q] for q in qs)
                    records.append(dict(mode=mode,name=name,sample=key,context=k,term=tag,grade=grade,n=present))
                    if grade!='unclear':table.append((grade=='yes',bool(present),group))
                strata=[]
                for g in sorted({w for x,y,w in table}):
                    sub=[(x,y) for x,y,w in table if w==g]
                    strata.append((len(sub),sum(x for x,y in sub),sum(y for x,y in sub)))
                n=sum(x for x,y,w in table);hits=sum(x and y for x,y,w in table)
                p=probability(strata,hits)
                scores.append(dict(mode=mode,name=name,sample=key,term=tag,hit=hits,tagged=n,other_hit=sum(not x and y for x,y,w in table),other=len(table)-n,
                                   unclear=len(eligible)-len(table),p=round(p,6)))
            for key,panels in [('initial',training),('reserve',reserve)]:
                for t in ('juice','red','black','white','head','flower','seed'):
                    evaluate(key,t,[(k,'yes' if props[t][n]=='attested' else 'no',g) for k,(n,g) in panels.items()])
            for key in ('flowers','petals'):
                for col in ('red','blue'):
                    flags=defaultdict(set)
                    for r in rows(HERE/key/'colours.tsv'):
                        k=alias.get(r['id'],r['id'])
                        if k not in ('H010','H089','H121'):flags[k].add(r[col].lower().strip())
                    assert len(flags)==126
                    evaluate(key,col,[(k,min(v,key=['yes','unclear','no'].index),'all') for k,v in flags.items()])
    for r in scores:r['adjusted']=min(1,r['p']*len(scores))
    output('transfers',scores)
    output('transfer-detail',records)
if __name__=='__main__':run()
