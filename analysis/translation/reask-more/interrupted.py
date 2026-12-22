"""One intervening unit in an exact frame."""
from collections import Counter
from check import D, pages, forms, seq, reference, rows, used, save, counter, units, addr

pp=pages()
data=[]
for s,ll in pp.items():
    for line in ll:
        if not line or line[0].kind!='line':
            continue
        for mode in ('index','trial'):
            u=list(units([line],mode))
            z=[seq(v) if all(m.certain for m in v) else () for v in u]
            c=list(map(counter,z))
            for i in range(len(u)-3):
                if not all(z[i:i+4]) or not c[i] or not c[i+3] or c[i][:2]!=c[i+3][:2]:
                    continue
                mm=sum(u[i:i+4],[])
                if len({m.seg for m in mm})!=1:
                    continue
                for j,extra in [(i+1,'after'),(i+2,'before')]:
                    data.append(dict(known=int(s in (125,196,199)),mode=mode,extra=extra,
                            tip=forms.get(z[j],'other'),middle=addr(u[j]),left=c[i][-1],right=c[i+3][-1],
                            delta=c[i+3][-1]-c[i][-1],**reference(mm)))
assert used <= {int(x['scan']) for x in rows(D/'sources.tsv')}
save(D/'interrupted.tsv',data)
print(Counter((r['mode'],r['tip'],r['extra'],r['delta']) for r in data if not r['known'] and r['tip']!='other'))
