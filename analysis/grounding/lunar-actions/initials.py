"""Exploratory check on the two initials and occurrences outside the wheels."""
from elsewhere import *
P='✚■●▲★✚';Q='▲■●▲★✚'
def audit():
    sky=range(121,127)
    areas=dict(sky=sky,zodiac=range(127,135),**sets,other=[n for n in inv if n not in set(sky)|set(range(127,135))|set().union(*sets.values())])
    rows=[]
    for name,pages in areas.items():
        for strict in [0,1]:
            rs=[r for n in pages for r in inv[n] if ok(r,strict)]
            cnt=co.Counter(r['signs'] for r in rs)
            alts=[k for k in cnt if k.startswith('✚') and len(k)>=4 and '▲'+k[1:] in cnt]
            rows.append(dict(area=name,strict=strict,scans=len(pages),groups=len(rs),hook=cnt[P],oval=cnt[Q],hook_types=sum(len(k)>=4 and k.startswith('✚') for k in cnt),both_types=len(alts),other_pairs=' '.join(k for k in alts if k!=P)))
    save('initials.tsv',rows)
    tests=next(row for row in read('shared.tsv') if row['test']=='bath')
    sel=tests['forms'].split(' | ')+[Q]
    full=[]
    for key in sel:
        for name,pages in areas.items():
            runs=[r['run'] for n in pages for r in inv[n] if ok(r,False) and r['signs']==key]
            full.append(dict(form=key,area=name,n=len(runs),sites=' '.join(runs)))
    save('alternatives.tsv',full)
if __name__=='__main__':audit()
