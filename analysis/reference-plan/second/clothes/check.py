"""Exploratory test of a single group at a fixed offset. Run from anywhere."""
from collections import defaultdict
from pathlib import Path
import csv
import json
import subprocess

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
C=A/'dictionary/10-review/visual/symbols/current'
GEM=('3','middle')
BULLS=[('1','inner'),('1','outer')]

def read(path,delimiter='\t'):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter=delimiter)

def page(path,delimiter='\t'):
    for row in read(path,delimiter):
        if int(row['scan'])>130:break
        if row['scan']=='130':yield row

def save(path,cols,records):
    with (HERE/path).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(records)

# Check the complete ordinary inventory, G13 whole, once for this scan.
words={int(r['word']):r for r in page(C/'words.tsv')}
loc=iter(page(C/'locations.tsv'))
held={int(r['ink']) for r in page(C/'held.tsv')}
outside={int(r['ink']) for r in page(A/'parallel/outside.csv',',')}
codes={r['code'] for r in read(C/'key.tsv')}
runs=defaultdict(list)
marks=subprocess.check_output(['node', A/'parallel/inventory.cjs','130'])
for raw in marks.splitlines():
    m=json.loads(raw)
    r=next(loc)
    assert (int(r['ink']), r['code'], r['variant'],r['part'],int(r['word']),r['status'])==(
        m['id'],m['code'] or '',m['variant'] or '',str(m['part'] or ''),m['word'],m['status'])
    assert m['id'] not in outside and not outside.intersection(m['aliases'])
    assert m['word'] in words
    m['known']=(m['status']=='form' and m['id'] not in held and m['code'] in codes
        and not m['feature'] and not m['tentative'] and not (m['code']=='G13' and not m['slants']))
    runs[m['word']].append(m)
assert next(loc,None) is None
dress={(r['panel'],r['ring'],int(r['head'])):r['dress'] for r in read(A/'grounding/dial/consensus.tsv')}
assert [i for i in range(1,17) if dress[*GEM,i]=='1']==[9,10,11,12]
rings=defaultdict(dict)
info=[]
for r in read(A/'grounding/zodiac130/spaces.tsv'):
    ring=(r['panel'],r['band'])
    if ring not in [GEM,*BULLS]:continue
    head=int(r['head'])
    ms=[m for w in r['refs'].split() for m in runs[int(w)]]
    assert all(int(r['panel']) in m['panels'] for m in ms)
    seq=[m['code'] if m['known'] else None for m in ms]
    rings[ring][head]=seq
    info.append([*ring,head,r['x'],r['y'],dress[*ring,head],r['refs'],
        ' '.join(str(m['id']) for m in ms),' '.join(str(m['id']) for m in ms if not m['known']),
        len(ms),sum(m['known'] for m in ms)])
save('positions.tsv','panel ring head x y garment references ink held total readable',info)

def at(seq,side,num):
    if not seq:return None
    s=seq if side=='first' else seq[::-1]
    if None in s[:num]:return None
    if len(s)<num:return 'short'
    return s[num-1]

def table(ring,task,rule):
    # Unknown position cannot be used to call either class. Keep it in the denominator.
    results=[[] for _ in range(6)]
    for h,seq in rings[ring].items():
        if h not in task:continue
        side,num,g=rule
        cur=at(seq,side,num)
        yes=task[h]
        k=(4 if yes else 5) if cur is None else (0 if yes else 1) if cur==g else (2 if yes else 3)
        results[k].append(h)
    tp,fp,fn,tn,u,v=results
    return (3*len(tp)+len(tn),*[len(l) for l in results], *[' '.join(map(str,l)) for l in results])

# Search both sides, using precisely the same set of candidates at every rotation.
rules=[]
for side in ('first','last'):
    for num in range(1,max(map(len,rings[GEM].values()))+1):
        for g in sorted({at(seq,side,num) for seq in rings[GEM].values()}-{None,'short'}):
            rules.append((side,num,g))
cols='tp fp fn tn unknown_dressed unknown_other heads_tp heads_fp heads_fn heads_tn heads_unknown_dressed heads_unknown_other'
rot=[]
for start in range(1,17):
    task={h:(h-start)%16<4 for h in range(1,17)}
    results=[(*rule,*table(GEM,task,rule)) for rule in rules]
    best=max(r[3] for r in results)
    rot.extend([[start,*r] for r in results if r[3]==best])
    if start==9:
        save('candidates.tsv','side offset group score '+cols,results)
        winners=[r[:3] for r in results if r[3]==best]
        observed=best
save('rotations.tsv','start side offset group score '+cols,rot)
print('candidates',len(rules),'best',winners,'score',observed,'of 24')
print('as high',len({r[0] for r in rot if r[4]>=observed}), 'of 16')
print([r for r in rot if r[0]==9])
transfer=[]
for ring in BULLS:
    task={h:dress[*ring,h]=='1' for h in rings[ring] if dress[*ring,h]!='?'}
    for rule in winners:
        transfer.append([*ring,*rule,len(rings[ring])-len(task),*table(ring,task,rule)[1:]])
save('bull.tsv','panel ring side offset group clothing_unknown '+cols,transfer)
print(transfer)
