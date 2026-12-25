"""Look up the three fixed D55 contrasts in entire detached book intervals."""
from pathlib import Path
import csv, json, subprocess
from collections import defaultdict, Counter

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
VIS=A/'dictionary/10-review/visual'
CUR=VIS/'symbols/current'
BOOK=A/'parallel'
SCANS=[114,*range(121,179)]
PARTS={128,132,156,164,165,171}
def table(f, delim='\t'):
    with f.open() as stream: yield from csv.DictReader(stream,delimiter=delim)
def save(file, fields, rows):
    with (HERE/file).open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(fields.split())
        writer.writerows(rows)

def current(name):
    for r in table(CUR/name):
        if int(r['scan'])>178:break
        if int(r['scan']) in SCANS: yield r
words={int(w['word']):w for w in current('words.tsv')}
positions=iter(current('locations.tsv'))
held={int(w['ink']) for w in current('held.tsv')}
outside={int(w['ink']) for w in table(BOOK/'outside.csv',',')}
codes={r['code'] for r in table(CUR/'key.tsv')}
# Detached classification from the reading book builder. A null row belongs
# to its own segment, never to the preceding physical line or turned band.
batches=json.loads((VIS/'batches.json').read_text())
dets={}
for n in SCANS:
    b=batches[str(n)]
    assert len(b['segments'])==len(b['rows'])
    dets[n]={seg for seg,row in zip(b['segments'],b['rows']) if row is None}

segments=defaultdict(list)
with subprocess.Popen(['node',BOOK/'inventory.cjs',*map(str,SCANS)],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        loc=next(positions)
        w=m['word']
        assert (int(loc['ink']),loc['code'],loc['variant'],int(loc['word']),loc['status'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
        assert not outside.intersection([m['id'],*m['aliases']])
        m['good']=words[w]['status']=='comparable'
        if m['good']:
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        n=m['scan']
        seg=int(words[w]['segment'])
        if seg in dets[n]:segments[n,seg].append(m)
    assert p.wait()==0 and next(positions,None) is None

# Pre-existing manual mapping puts two book intervals in ONE space on this spread.
# Preserve that whole interval. Do not select either isolated fragment.
joins=[]
for r in table(A/'grounding/zodiac130/spaces.tsv'):
    segs=list(map(int,r['segments'].split()))
    if len(segs)>1:
        assert all((130,seg) in segments for seg in segs)
        joins.append(segs)
        for seg in segs[1:]:
            segments[130,segs[0]].extend(segments.pop((130,seg)))

def seq(ms):return tuple(m['code'] for m in ms)
def label(ms):
    return ' '.join(str(m['id'])+('/'+str(m['part']) if m['part'] else '') for m in ms)
def eligible(ms):
    return all(m['good'] and m['line'] is None for m in ms)
def status(ms):
    if eligible(ms):return 'complete'
    if all(m['status'] in ('separate','folio') or m['feature'] for m in ms):return 'outside_text'
    return 'held'
def zone(n):
    return 'partial' if n in PARTS else 'full'

# Exact pooled guide groups from the split passages in review/readers.md.
firm={r['split_folio']:(int(r['left']),int(r['right'])) for r in table(HERE.parents[1]/'review/sites.tsv') if r['firm']=='1' and r['split_inner']=='1' and r['joined_inner']=='0'}
assert firm=={'f27r':(53012010,53012013),'f55r':(109011005,109011008),'f43v':(86016017,86016021)}
bases={'f27r':('G2 G296 G75','G4 G296 G75'),
       'f55r':('G2 G296 G75','G3 G296 G296 G64 G75'),
       'f43v':('G1 G87 G3 G75','G2 G296 G75')}
qs={}
for fol,(left,right) in bases.items():
    u,v=tuple(left.split()),tuple(right.split())
    assert u[-1]==v[-1]=='G75'
    qs[fol]={'left':u,'right':v,'both':u+v,'single':u[:-1]+v,'left_short':u[:-1],
             'reverse_both':v+u,'reverse_single':v[:-1]+u}
# Positive controls from earlier isolation study. Ignore the seed label itself.
control=segments[129,28]
assert len(control)==7 and eligible(control)
qs['f71r_control']={'left':seq(control[:4]),'right':seq(control[4:]),'both':seq(control)}

index=[]
results=[]
for (n,seg),ms in sorted(segments.items()):
    index.append([zone(n),n,seg,status(ms),len(ms),ms[0]['id'],ms[-1]['id']])
    if not eligible(ms):continue
    for fol,types in qs.items():
        if fol=='f71r_control' and abs(n-129)<=1:continue
        for role,pattern in types.items():
            if seq(ms)!=pattern:continue
            l,t,r,b=zip(*(m['box'] for m in ms))
            results.append([fol,role,zone(n),n,words[ms[0]['word']]['folio'],seg,label(ms),
                ' '.join(str(x) for x in dict.fromkeys(m['word'] for m in ms)),
                ' '.join(f"{m['id']}:{m['variant']}" for m in ms if m['variant']),
                ' '.join(f"{m['id']}:{','.join(map(str,m['aliases']))}" for m in ms if m['aliases']),
                min(l),min(t),max(r),max(b)])
save('inventory.tsv','sample scan segment status positions first last',index)
save('hits.tsv','case role sample scan folio segment ink runs assigned_variants aliases x1 y1 x2 y2',results)
counts=Counter((k,r,s) for k,r,s,*_ in results)
save('counts.tsv','case role full partial',[[k,r,counts[k,r,'full'],counts[k,r,'partial']] for k,rs in qs.items() for r in rs])
print('joined whole spaces',joins)
print(Counter((z,s) for z,_,_,s,*_ in index))
print(counts)

# Distinguish an unavailable answer from an incompatible sequence. Keep each
# doubtful location as a single wildcard here only. No extra strokes or gaps.
# This is a sensitivity list, never a set of confirmed matches.
held_candidates=[]
for (n,seg),ms in sorted(segments.items()):
    if status(ms)!='held':continue
    if any(m['status'] in ('separate','folio') or m['feature'] for m in ms):continue
    uncertain=[m for m in ms if m['status']=='open' or m['tentative'] or m['id'] in held]
    for fol,types in qs.items():
        if fol=='f71r_control':continue
        for role,pattern in types.items():
            if len(pattern)!=len(ms):continue
            if all(m in uncertain or m['code']==t for m,t in zip(ms,pattern)):
                held_candidates.append([fol,role,zone(n),n,seg,label(ms),label(uncertain)])
save('unknown.tsv','case role sample scan segment ink uncertain',held_candidates)
# Count complete rows long enough for an exact match, including small samples.
lengths=Counter((zone(n),len(ms)) for (n,sg),ms in segments.items() if eligible(ms))
save('lengths.tsv','locations full partial',[[k,lengths['full',k],lengths['partial',k]] for k in sorted({i for z,i in lengths})])
