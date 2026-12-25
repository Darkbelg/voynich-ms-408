"""Reconcile the archived site register with the current shared visual book."""
from pathlib import Path
import csv, subprocess, json, collections
here=Path(__file__).resolve().parent
a=here.parent
plan=a/'rescan/distinct/retry/prior-work/plan'
def read(p):
    with p.open() as f: yield from csv.DictReader(f,delimiter='\t')
sites=list(read(plan/'sites.tsv'))
scans=sorted({s['scan'] for s in sites})
d=collections.defaultdict(list)
for line in subprocess.check_output(['node',a/'parallel/inventory.cjs',*scans]).splitlines():
    m=json.loads(line)
    d[m['scan']].append(m)
words={int(w['word']):w for w in read(a/'dictionary/10-review/visual/symbols/current/words.tsv')}
with (here/'sites.tsv').open('w') as f:
    t=csv.writer(f,delimiter='\t',lineterminator='\n')
    t.writerow('site folio ink part aliases word before after register code variant slants returnVariant tentative feature status box'.split())
    for s in sites:
        for m in d[int(s['scan'])]:
            if any(int(s['first_ink'])<=j<=int(s['last_ink']) for j in [m['id'],*m['aliases']]):
                w=words[m['word']]
                t.writerow([s['site'],s['folio'],m['id'],m['part'],' '.join(map(str,m['aliases'])),m['word'],w['before'],w['after'],w['register'],*[m.get(k) for k in 'code variant slants returnVariant tentative feature status'.split()],' '.join(map(str,m['box']))])
