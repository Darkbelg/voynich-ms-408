from corpus import *
from itertools import product
def main():
    run(['sha256sum','-c','--quiet','design/heading.sha256'])
    rows={(r['scan'],int(r['row'])):r for r in read(ROOT.parent/'blocks/tests/lines.tsv')}
    blocks=[b for b in read(ROOT.parent/'readings-g7/results/blocks.tsv') if b['family']=='strict' and b['stage']=='check']
    assert len(blocks)==109
    out=[];audit=[]
    for tall in [('G7',),('G7','G3')]:
        for label,lows in [('alone',[()]),('joined',[('G2',)]),('raised_allowed',[('G2',),('G5',)]),
                           ('separate_allowed',[('G2',),('G5',),('G296','G296')])]:
            for more in ([False] if label=='alone' else [False,True]):
                targets=[(t,)+s+(('G296',) if more else ()) for t,s in product(tall,lows)]
                rule='/'.join(tall)+'_'+label+('_plus_one' if more else '')
                attempts=[]
                for b in blocks:
                    n=b['scan'];a=int(b['first']);z=int(b['last'])
                    hits=[]
                    for i in range(a,z+1):
                        r=rows[n,i];g=tuple(r['groups'].split());ink=r['ink'].split()
                        for j in range(len(g)):
                            if any(g[j:j+len(q)]==q for q in targets):hits.append((i,j,ink[j]))
                    first=bool(hits and hits[0][:2]==(a,0))
                    if rule=='G7_alone':
                        assert int(b['starts'])==first and len(hits)==int(b['opening'])+int(b['later'])
                    attempts.append(dict(rule=rule,scan=n,line=a,end=z,initial=int(first),alone=int(first and len(hits)==1),
                                         repeat_line=int(first and sum(p[0]==a for p in hits)>1),n=len(hits),
                                         ink=' '.join(k for i,j,k in hits)))
                audit.extend(attempts)
                out.append(dict(rule=rule,blocks=len(attempts),**{k:sum(r[k] for r in attempts) for k in ('initial','alone','repeat_line','n')},
                                elsewhere=sum(r['n']>0 and not r['initial'] for r in attempts)))
    save(OUT/'heading.tsv',out)
    save(OUT/'heading-checks.tsv',audit)
if __name__=='__main__':main()
