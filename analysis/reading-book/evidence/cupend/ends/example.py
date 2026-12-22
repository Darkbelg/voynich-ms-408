"""Exploratory follow-up selected after the reserve comparison."""
from collections import Counter, defaultdict

from .test import OUT, PARTS, RESERVE, book, collect, data, locate, rows, write

# Find the candidate by ink ID. Within collect, the left half is stored in reverse.
rs = {s:collect(data(rr),3) for s,rr in rows(book()).items() if s not in PARTS|{129,130}}
a,b = next(rec[:2] for group in rs[200].values() for rec in group['gap']
           if rec[3][-1].ink == 200036021)
report = []
counts = defaultdict(Counter)
for s,blocks in rs.items():
    split = 'reserve' if s in RESERVE else 'development'
    for kind,pool in blocks[a[0],b[0]].items():
        if not pool:
            continue
        left = sum(x==a for x,y,*_ in pool)
        right = sum(y==b for x,y,*_ in pool)
        both = sum(x==a and y==b for x,y,*_ in pool)
        expected = left*right/len(pool)
        counts[split,kind].update(edges=len(pool),left=left,right=right,
                                  both=both,expected=expected)
        for rec in pool:
            if rec[1]==b:
                report.append(dict(split=split,scan=s,role=kind,**locate(rec),
                                   full_match=int(rec[0]==a),same_edges=len(pool),
                                   same_left=left,same_right=right))
write(OUT/'example.tsv',report)
write(OUT/'example-summary.tsv',[dict(split=split,role=kind,**c)
                                 for (split,kind),c in counts.items()])

# How concentrated are the reserve hits? Name each pattern by its first qualifying site.
with (OUT/'gaps-cases.tsv').open() as f:
    import csv
    ids = {int(t['ink']) for t in csv.DictReader(f,delimiter='\t')
           if t['split']=='reserve' and t['length']=='3' and t['specific']=='1'}
patterns = defaultdict(list)
for s,blocks in rs.items():
    if s in RESERVE:
        for group in blocks.values():
            for rec in group['gap']:
                ink = rec[3][-1].ink
                if ink in ids:
                    patterns[rec[:2]].append(ink)
assert sum(map(len,patterns.values())) == len(ids)
write(OUT/'patterns.tsv',[dict(first_ink=min(inks),hits=len(inks),locations=','.join(map(str,sorted(inks))))
                          for inks in patterns.values()])
