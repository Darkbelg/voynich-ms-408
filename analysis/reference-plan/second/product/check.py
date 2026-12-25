"""Look for a possible expression following F113 on scan 176. G13 whole."""
import csv, subprocess, json
from pathlib import Path
from collections import defaultdict
HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
CUR=A/'dictionary/10-review/visual/symbols/current'
def read(p,sep='\t'):
    with open(p) as fh:
        yield from csv.DictReader(fh,delimiter=sep)
def scan(name):
    for r in read(CUR/name):
        if int(r['scan'])==176:yield r
        if int(r['scan'])>176:break
def write(name,header,rows):
    with open(HERE/name,'w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

words={int(w['word']):w for w in scan('words.tsv')}
refs=iter(scan('locations.tsv'))
held={int(w['ink']) for w in scan('held.tsv')}
outside={int(r['ink']) for r in read(A/'parallel/outside.csv',',')}
codes={r['code'] for r in read(CUR/'key.tsv')}
runs=defaultdict(list)
marks=subprocess.check_output(['node',A/'parallel/inventory.cjs','176'],text=True)
for record in marks.splitlines():
    m=json.loads(record)
    ref=next(refs)
    w=m['word']
    assert (int(ref['ink']),int(ref['word']),ref['code'],ref['variant'],ref['status'])==(
        m['id'],w,m['code'] or '',m['variant'] or '',m['status'])
    assert not outside.intersection([m['id'],*m['aliases']])
    if words[w]['status']=='comparable':
        assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
    runs[w].append(m)
assert next(refs,None) is None
blocks={}
for r in read(A/'translation/paired_labels/blocks.tsv'):
    if int(r['scan'])>176:break
    if r['vessel'] in ('V25','V26'):
        line=int(r['line'])
        blocks[line]=list(map(int,r['words'].split()))
        assert all(m['line']==line or m['line'] is None for w in blocks[line] for m in runs[w])
        assert all(m['line'] is None or m['word'] in blocks[line] for m in [q for these in runs.values() for q in these if q['line']==line])
assert sorted(blocks)==list(range(9,20))
def form(m,strict):
    if m['status']!='form' or m['tentative'] or m['feature'] or m['id'] in held:return None
    if strict:return tuple(m.get(k) for k in ('code','variant','slants','returnVariant','contact'))
    return m['code']
def key(w,strict):
    if words[w]['status']!='comparable':return None
    return tuple(form(m,strict) for m in runs[w])
assert key(17602801,True)==key(blocks[11][-1],True) and len(key(17602801,True))==6
print('F113 full repeat, including variants',blocks[11][-1])
ids=lambda w: str(runs[w][0]['id'])
def fmt(lst):return ' '.join(map(str,lst)) or '-'
write('scope.tsv','line word first last box status left right held',(
    (line,w,ids(w),runs[w][-1]['id'],words[w]['box'],words[w]['status'],words[w]['before'],words[w]['after'],
     fmt([m['id'] for m in runs[w] if not form(m,1)])) for line in blocks for w in blocks[line]))
out=[]
for strict in (True,False):
    def all_r(key_0,lo,hi):
        return [ids(w) for r in range(lo,hi+1) for w in blocks[r] if key(w,strict)==key_0]
    def windows(key_0,lo,hi):
        hits=[]
        for r in range(lo,hi+1):
            ms=[m for w in blocks[r] for m in runs[w] if m['line']==r]
            assert len({words[m['word']]['segment'] for m in ms})==1
            for i in range(len(ms)-len(key_0)+1):
                if tuple(form(m,strict) for m in ms[i:i+len(key_0)])==key_0:hits.append(ms[i]['id'])
        return hits
    for w in blocks[12]:
        k=key(w,strict)
        if k is None or len(k)<2:continue
        row=['strict' if strict else 'pooled',w,ids(w),len(k)]
        for rule in (all_r,windows):
            row += [fmt(rule(k,a,b)) for a,b in [(9,11),(13,13),(14,19)]]
        out.append(row)
write('results.tsv','comparison word first size prior_runs next_runs later_runs prior_spans next_spans later_spans',out)
# Post-count sensitivity to the one open position. Keep the high-link runs
# in recorded order. The map omits the unresolved link from physical line 13.
line13=[m for w in blocks[13] for m in runs[w]]
assert [m['id'] for m in line13 if not form(m,1)]==[176033001]
masks=[]
for w in blocks[12]:
    k=key(w,False)
    if k is None or any(key(u,False)==k for r in range(9,12) for u in blocks[r]):continue
    for target in blocks[13][:2]:
        alt=runs[target]
        if len(alt)==len(k):
            diffs=[m['id'] for c,m in zip(k,alt) if form(m,False) not in (None,c)]
            masks.append((w,'whole',target,fmt(diffs)))
    early=line13[:len(k)]
    diffs=[m['id'] for c,m in zip(k,early) if form(m,False) not in (None,c)]
    masks.append((w,'first-span',blocks[13][0],fmt(diffs)))
write('masked.tsv','line12 kind line13 conflicting_ink',masks)
