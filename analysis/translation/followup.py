"""Shorter F133 reading, extended f101r block and independent H107 forecast."""
from corpus import *
def main():
    d=plants()
    pp=pages()
    h=herbal(pp,d)
    groups={k:v for k,v in h.items() if k not in ('H051','H079','H083','H087','H120')}
    for e in (15,19):groups['f101r-'+str(e)]=select(pp[178],lambda m:10<=m.seg<=e)
    for k,i,j in [('V38',19,23),('F198',1,10),('F205',24,28)]:
        groups[k]=select(pp[180],lambda m:i<=m.seg<=j)
    targets={'F133':'G87 G7a G2 G87 G63','short':'G7a G2 G87 G63',
             'triangle':'G1 G87 G3 G75','cups':'G2 G87 G3 G75'}
    for k,scan,ink,n in [('F237-right',182,182104001,5),('F237-left',182,182103001,5),
                  ('orchid1',180,180002005,4),('orchid2',180,180002009,4),('orchid3',180,180002042,5)]:
        z=[m for l in pp[scan] for m in l if ink<=m.ink<ink+n]
        assert len(z)==n
        targets[k]=' '.join(seq(z))
    results=[]
    for strict in (True,False):
        for k,ll in groups.items():
            runs=candidates(ll,'index',strict)
            trial=candidates(ll,'trial',strict)
            ww=candidates(ll,'line',strict)
            for name,s in targets.items():
                q=tuple(s.split()) if strict else tuple(re.sub('[a-z]$','',x.split('.')[0]) for x in s.split())
                if name.startswith('F237') and k!='H107':continue
                if name.startswith('F237'):
                    neighbours=[mm for z in ww for mm in ww[z] if
                       len(z)==5 and sum(a!=b for a,b in zip(z,q))==1 or
                       len(z)==4 and any(q[:i]+q[i+1:]==z for i in range(5)) or
                       len(z)==6 and any(z[:i]+z[i+1:]==q for i in range(6))]
                else: neighbours=[]
                results.append(dict(target=name,context=k,strict=int(strict),codes=' '.join(q),
                    indexed=len(runs[q]),trial=len(trial[q]),row=len(ww[q]),indexed_ink=' / '.join(map(addr,runs[q])),
                    all_ink=' / '.join(map(addr,ww[q])),boxes=' / '.join(map(boxes,ww[q])),
                    edits=' / '.join(map(addr,neighbours))))
    save('followup.tsv',results)
    for strict in (1,0):
        for tag in targets:
            sub=[r for r in results if r['strict']==strict and r['target']==tag and r['context'].startswith('H')]
            print(strict,tag,*(sum(bool(r[f]) for r in sub) for f in ('indexed','trial','row')))
if __name__=='__main__':main()
