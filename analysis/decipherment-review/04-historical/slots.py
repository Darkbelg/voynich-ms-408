"""Look for a repeated second field of a gloss, across the 17 different proposed targets."""
import csv,re,collections
from pathlib import Path
with open('slots.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['edition','separator','face','line','second','raw'])
    for ed in ('ZL3b','IT2a'):
        targets={r['target'] for r in csv.DictReader(open('../03-plants/recurrence.csv'))
                 if r['edition']==ed and r['case'].startswith('P') and r['case']!='P30'}
        assert len(targets)==17
        for split in ('split','join'):
            seen=set()
            for n,t in enumerate(Path('../../../handoff/sources/'+ed+'-n.txt').read_text().splitlines(),1):
                m=re.match(r'^<(f\w+)\.\d+,.P0>\s+(.*)',t)
                if not m or m[1] not in targets or m[1] in seen: continue
                seen.add(m[1])
                a=m[2].removeprefix('<%>').split('<->')[0].removesuffix('<$>')
                a=a.replace(',','.' if split=='split' else '').split('.')
                word=a[1] if len(a)>1 and re.fullmatch("[a-z']+",a[1]) else ''
                w.writerow([ed,split,m[1],n,word,m[2]])
            assert seen==targets
