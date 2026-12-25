from pathlib import Path
import csv
h=Path(__file__).resolve().parent
def read(p):
    with p.open() as f:yield from csv.DictReader(f,delimiter='\t')
cases=[r for r in read(h.parent/'4/training.tsv') if (r['division'],r['row'],r['alternative'],r['context'])==('index','42','book','middle')]
inks={int(i) for r in cases for k in ('middle','next') for i in r[k].split()}
marks={int(m['ink']):m for m in read(h.parents[1]/'dictionary/10-review/visual/symbols/current/locations.tsv') if int(m['ink']) in inks}
def first(r):return int(r['middle'].split()[0])
def box(r):
    b=[list(map(int,marks[int(i)]['box'].split())) for i in (r['middle']+' '+r['next']).split()]
    return ' '.join(str((min if i<2 else max)(x[i] for x in b)) for i in range(4))
import json,subprocess
line={m['id']:m['line'] for x in subprocess.check_output(['node',h.parents[1]/'parallel/inventory.cjs','137','139','152','183','199']).splitlines() for m in [json.loads(x)]}
rows=[]
for r in cases:
    if r['matches']!='1':continue
    def add(t):
        rows.append((t['scan'],t['sheet'],t['folio'],first(t),int(t['middle'].split()[-1]),int(t['next'].split()[-1]),box(t),t['matches'],2 if t['matches']=='1' else 3))
    add(r)
    options=[q for q in cases if q['scan']==r['scan'] and q['matches']=='0']
    if options:
        add(min(options,key=lambda q:(abs(line[first(r)]-line[first(q)]),abs(first(q)-first(r)),first(q))))
    else:print('no control',r['folio'])
rows.sort()
with (h/'sites.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('scan sheet folio start disputed end box same_follower prediction'.split())
    w.writerows(rows)
(h/'photographs.txt').write_text(' '.join(sorted(set(x[0] for x in rows)))+'\n')
