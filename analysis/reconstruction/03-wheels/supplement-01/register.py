"""Index independent material and point to loci that need a second look."""
from prepare import *
from collections import Counter
ledger=read('ledger.csv')
def counts(path,keys):
    return Counter(tuple(r[k] for k in keys) for r in read(path,'\t'))
key=['reader','scan','panel']
singles=counts('single-reader.tsv',key)
flags=counts('boundary-flags.tsv',key)
detail=counts('new-spans.tsv',key)
routes=counts('runs.tsv',key)
gaps=counts('gap-audit.tsv',key)
with (work/'readers.md').open('w') as f:
    print('''# Readers and batches

Use a batch letter to open the original notes. [Ledger](ledger.csv) lists the separate tables and briefs. Counts below omit [the revisited row](revisited.tsv). Single means a new box with no intersection with the partner’s recorded boxes in either version. Review means a box touching one or more [boundary windows](boundary-windows.csv). The categories may overlap. The values in [gap-audit.tsv](gap-audit.tsv) are following estimates in the local traversal described in the notes. A dash means no estimate. [Exceptions and conventions](caveats.md).

Reader | Notes | Runs | Spans | Single | Review | Gaps
---|---|---|---|---|---|---''',file=f)
    for r in sorted(set(l['reader'] for l in ledger)):
        refs=' '.join(f"[{l['batch']}]({l['report']})" for l in ledger if l['reader']==r)
        def n(c):return sum(v for k,v in c.items() if k[0]==r)
        print(r,refs,n(routes),n(detail),n(singles),n(flags),n(gaps) or '–',sep=' | ',file=f)
    print('''\n## By panel

Both sets of indices refer to the same original TIFF coordinates. The [single-reader register](single-reader.tsv) and [boundary flags](boundary-flags.tsv) supply exact locations. Use [maps](maps.md) for spatial context.

Scan | Panel | Reader | Runs | Spans | Single | Review | Gaps
---|---|---|---|---|---|---|---''',file=f)
    for p in read('paired-coverage.csv'):
        s,panel=p['scan'],p['panel']
        for field in ('a','b'):
            r=p[field]
            k=r,s,panel
            print(s,panel,r,routes[k],detail[k],singles[k],flags[k],gaps[k] or '–',sep=' | ',file=f)
