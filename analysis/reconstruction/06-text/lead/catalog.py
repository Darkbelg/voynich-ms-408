from sources import *
from collections import defaultdict,Counter
orders=defaultdict(list)
for a in rows('assignment.csv'):orders[a['reader']].append(a['scan'])
counts=Counter(a['reader'] for a in rows('provenance.csv'))
with open('ledger.csv','w') as f,open('readers.md','w') as g:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('reader agent model effort context role order status briefs notes raw correction exported'.split())
 print('# Assignments and original records\n\nThe same ten readers continued through [a](brief.md), [b](more.md) and [c](next.md). Batch a is at the root of each reader directory. Every batch retains its own original crops and reports. The third batch covers only dense scans through 205. The [ledger](ledger.csv) records the settings requested and used through the native launch interface. No model override, independent runtime attestation or external model call. No recursive launches.\n\n| Reader | Assigned scan order | Notes and original observations | Separate corrections |\n|---|---|---|---|',file=g)
 for r,seq in orders.items():
    p=Path('readers')/r
    files=[p,p/'b',p/'c']
    cor=[d for d in files if (d/'corrected.tsv').exists()]
    fmt=lambda paths:' '.join(str(d) for d in paths)
    w.writerow([r,'/root/r'+r,'inherited','low','fork_turns none','visual reader',' '.join(seq),'a b c delivered','brief.md more.md next.md',fmt([d/'notes.md' for d in files]),fmt([d/'spans.tsv' for d in files]),fmt([d/'corrected.tsv' for d in cor]),counts[r]])
    refs=' · '.join(f'[{b}]({d}/notes.md) [raw]({d}/spans.tsv)' for b,d in zip('abc',files))
    corr=' · '.join(f'[{d.name}]({d}/corrections.md) [data]({d}/corrected.tsv)' for d in cor)
    print(f"| {r} | {' '.join(seq)} | {refs} | {corr} |",file=g)
with open('sources.md','w') as f:
 print('# Local Yale originals\n\nYale University Library, Beinecke MS 408. Accessed in this checkout on 2026-12-17. [Index](../../../index.csv) and [panel navigation](../../../inventory/panels.csv) give order, image identifier and panel bounds. [Source manifest](sources.csv) contains dimensions, TIFF hashes, local paths and Yale URLs. The index supplies no download date or edition beyond the identified image. No external fetch. The overview number within each contact sheet runs from left to right. For derivative origins see [context](lead/sources.py), [passages](lead/passages.py), [disputed ends](lead/ends.py), [side lanes](lead/lanes.py), [centres](lead/side.py), [row strips](lead/register.py), [inspection windows](lead/check.py) and [reader notes](readers.md).\n\n| Scan | Panel | Local | Yale | Overview |\n|---|---|---|---|---|',file=f)
 for i,r in enumerate(rows('sources.csv')):
    print('| {} | {} | [TIFF]({}) | [original]({}) | [view]({}) |'.format(r['scan'],r['panels'].replace('|',' and '),r['local_from_06'],r['original_url'],f'lead/context-{i//4}.jpg'),file=f)
