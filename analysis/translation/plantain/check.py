"""Reproduce the preselected plantain checks. No editorial alphabet is used."""
from pathlib import Path
import math, sys, hashlib
from collections import Counter, defaultdict
from itertools import groupby

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as C
A=HERE.parents[1]
ROOT=A.parent

for l in (HERE/'predictions.sha256').read_text().splitlines():
    digest,name=l.split()
    assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest

def save(name,rows):
    C.save(HERE/name,rows)

photos={int(r['order']):r for r in C.rows(ROOT/'index.csv')}
books=C.pages()
drawings={r['id']:r for r in C.rows(C.INDEX/'voynich.tsv')}
herbs=C.herbal(books,drawings)
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv')}
starts={(s,line[0].line):line[0].ink for s,ls in books.items() for line in ls if line and line[0].kind=='line'}
segment_starts={m.ink for ls in books.values() for line in ls if line for i,m in enumerate(line) if not i or line[i-1].seg!=m.seg}
queries={'full':('G64','G5','G296','G75'),'short':('G5','G296','G75')}
design={'f25v':'discovery', 'f43v':'discovery', 'f51v':'previous','f47r':'previous',
        'f87v':'primary','f102v2.1-7':'primary',
        'f101v.1-3':'secondary','f100r.1-4':'secondary','f2v':'secondary',
        'f44v':'secondary','f6r':'secondary','f90r1':'secondary',
        'f32r':'ambiguous','f14v':'open','f102v2.8-17':'local',
        'f101v.4-10':'local','f100r.5-10':'local','f87v.1-9':'detail','f87v.10-16':'detail'}
units={}
def add(name,kind,ll):
    lines=[line for line in ll if line and line[0].kind=='line']
    if not lines:return
    assert name not in units
    units[name]=(kind,lines)
for h,ll in herbs.items():
    folio=drawings[h]['folio']
    if folio not in units:
        add(folio,'herbal',ll)
for lo,hi in [(1,9),(10,16)]:
    add(f'f87v.{lo}-{hi}','herbal',[l for l in herbs['H119'] if l and lo<=l[0].line<=hi])
ends=defaultdict(list)
for r in C.rows(A/'reading-book/layout/anchors.tsv'):
    if r['kind']=='line' and r['decision']=='end':
        ends[int(r['scan'])].append(int(r['row']))
for s in sorted({int(d['scan']) for d in drawings.values() if d['id'].startswith('F')}):
    lo=1
    for hi in ([3,10] if s==179 else sorted(ends[s])):
        ll=[line for line in books[s] if line and line[0].kind=='line' and lo<=line[0].line<=hi]
        if (s==164 and hi>16) or (s==180 and hi<=10):
            # The right panels of 164 are H entries. 180 rows 1–10 continue 179.
            lo=hi+1
            continue
        x=ll[0][0].box[0]
        folios={161:'f88r',162:'f88v' if x<3000 else 'f89r1' if x<5500 else 'f89r2',
            163:'f89v2',164:'f89v1',175:'f99r',176:'f99v',177:'f100r',178:'f100v' if hi<=9 else 'f101r',
            179:'f101v',180:'f102r1' if hi<=23 else 'f102r2',181:'f102v2',182:'f102v1'}
        add(f'{folios[s]}.{lo}-{hi}','ingredient',ll)
        lo=hi+1
assert set(design)<=units.keys(), set(design)-units.keys()
excluded={units[k][1][0][0].scan for k in design}|{178,180}
# Exclude 178 since f101r was previously studied, and the other photograph
# carrying the continuation of 179. Other 180 panels are consequently reserved.
counts=[]
hits=[]
for key,(kind,ll) in units.items():
    s=ll[0][0].scan
    tier=design.get(key,'reserved' if s in excluded else 'control')
    c=Counter()
    for line in ll:
        for i,m in enumerate(line):
            edge=m.ink==starts[s,m.line]
            segment=m.ink in segment_starts
            if m.before:
                c['indexed']+=1
                if not edge:c['internal_runs']+=1
                if not segment:c['interior_runs']+=1
                if not edge and all(q.certain for q in line if q.word==m.word):c['eligible']+=1
            for name,query in queries.items():
                j=i+len(query)
                mm=line[i:j]
                if C.seq(mm)!=query or not all(q.certain for q in mm):continue
                idx=bool(m.before and mm[-1].after and m.word==mm[-1].word)
                trial=bool((i==0 or line[i-1].trial in ('space','end','sentence')) and
                           (j==len(line) or mm[-1].trial in ('space','end','sentence')) and
                           all(q.trial=='none' for q in mm[:-1]))
                embedded=name=='short' and i>0 and line[i-1].base=='G64'
                if embedded and not (idx or trial):continue
                c[name+'_any']+=1
                c[name+'_indexed']+=idx
                c[name+'_initial']+=idx and edge
                c[name+'_trial']+=trial
                c[name+'_both']+=idx and trial
                c[name+'_internal']+=idx and not edge
                c[name+'_strict']+=idx and trial and not segment
                hits.append(dict(unit=key,tier=tier,pattern=name,scan=s,folio=key.split('.')[0],
                    row=m.line,segments=' '.join(map(str,dict.fromkeys(q.seg for q in mm))),
                    ink=C.addr(mm),aliases=' '.join(str(a) for q in mm for a in q.aliases),
                    box=C.boxes(mm),forms=' '.join(C.seq(mm)),
                    runs=' '.join(map(str,dict.fromkeys(q.word for q in mm))),
                    indexed=int(idx),trial=int(trial),line_start=int(edge),segment_start=int(segment),
                    after_G64=int(embedded),before_run=words[m.word]['before'],after_run=words[mm[-1].word]['after'],
                    trial_left=line[i-1].trial if i else 'start',trial_after=' '.join(q.trial for q in mm),
                    left_px=m.box[0]-line[i-1].box[2] if i else '',
                    right_px=line[j].box[0]-mm[-1].box[2] if j<len(line) else '',
                    local='../../../'+photos[s]['file'],original=photos[s]['yale_original_url'],
                    book=f'../../reading-book/index.html#{s}/{m.ink}/{m.part or 0}'))
    cols=['indexed','internal_runs','interior_runs','eligible']+[f'{pat}_{measure}' for pat in queries
          for measure in ['any','indexed','initial','trial','both','internal','strict']]
    counts.append(dict(unit=key,tier=tier,kind=kind,scan=s,first=ll[0][0].line,last=ll[-1][0].line,
            first_ink=ll[0][0].ink,last_ink=ll[-1][-1].ink,box=C.boxes([m for l in ll for m in l]),
            **{k:c[k] for k in cols}))

save('units.tsv',counts)
save('hits.tsv',hits)
controls=[]
summaries=[]
for r in counts:
    if r['tier'] not in ('primary','secondary','open','ambiguous','previous','discovery'):continue
    pool=[b for b in counts if b['tier']=='control' and b['kind']==r['kind'] and b['eligible']]
    def distance(b):
        return abs(math.log(b['eligible']/r['eligible'])), b['scan'], b['first']
    close=sorted(pool,key=distance)[:12]
    assert len(close)==12
    for rank,b in enumerate(close,1):
        controls.append(dict(target=r['unit'],rank=rank,log_distance=round(distance(b)[0],6),**b))
    for pat in queries:
        summaries.append(dict(unit=r['unit'],tier=r['tier'],pattern=pat,
            indexed=r[pat+'_indexed'],internal=r[pat+'_internal'],strict=r[pat+'_strict'],
            controls_with_internal=sum(b[pat+'_internal']>0 for b in close),
            controls_with_strict=sum(b[pat+'_strict']>0 for b in close),
            controls=len(close),target_eligible=r['eligible'],
            controls_eligible=sum(b['eligible'] for b in close)))
save('controls.tsv',controls)
save('comparisons.tsv',summaries)
for k in ('herbal','ingredient'):
    sub=[r for r in counts if r['tier']=='control' and r['kind']==k]
    print(k,'unselected',len(sub),'units',sum(r['eligible'] for r in sub),'eligible')
    for pat in queries:
        print(pat, 'units with internal',sum(r[pat+'_internal']>0 for r in sub),'units with strict',sum(r[pat+'_strict']>0 for r in sub))

# Recheck positions in the complete corpus irrespective of a panel association.
position=Counter()
for s,ll in books.items():
    for line in ll:
        if not line or line[0].kind!='line':continue
        for word,marks in groupby(line,key=lambda m:m.word):
            mm=list(marks)
            if not all(m.certain for m in mm):continue
            t=C.seq(mm)
            label='full' if t==queries['full'] else 'short' if t==queries['short'] else 'other'
            if label=='other':continue
            i='initial' if line[0].ink==mm[0].ink else 'internal'
            position[label,i]+=1
print(position)
save('position.tsv',[dict(pattern=k,initial=position[k,'initial'],internal=position[k,'internal']) for k in queries])

# Independent visual descriptions recorded from ordinary TIFFs for a subset of the systematic search.
observations={
    50003020:"Two offset lobes. Upper loop looks split. Pale curl over the two cups under a horizontal bar, apparently detached or extremely fine contact. One extra independent cup, pocket with down-right edge approaching loop below.",
    50005014:"Clearer upper loop on the first sign. Raised curl over paired feet with possible fine contact. One extra cup and a pocket whose right side descends toward the high loop below. Contact there unclear.",
    86004001:"Open lower lobe, narrow waist, open upper arch. Keep G63 as a rival. Dark raised hook seems to meet bar over two feet, right foot short. One extra cup crowded by descent from above and loop from below. Separate pocket descending at right.",
    106006007:"Lower loop then narrow eye. Heavy detached teardrop above paired cups, one extra short angular cup, pocket with tail from right side.",
    181007009:"Faint small high brown mark with no clear connection above two barred feet. One distinct additional cup touching pocket whose right side descends toward leaf pigment. Bar just above has two unmarked cups by contrast.",
    181012004:"Taller narrow raised loop with possible faint link. Two joined low feet and one additional pale cup. Right side of last pocket descends.",
    6009002:"Under green blade. Raised dark bent mark over an unusually long shared bar, possible contact. Low left cup and shallow second foot. One extra cup nearly touches final enclosed pocket with right drop.",
    88008015:"Near striped capsule. Pale bar between first two cups, angular small mark apparently detached above. Third cup and descending pocket. No clear contact with a projection from above.",
    93005005:"Raised weak brown curl, uncertain gap. Pair under bar then extra cup almost touching low pocket with thin long diagonal tail down toward left.",
    177005032:"High narrow curl, very fine trace down to bar above pair. One independent cup, then strong descending pocket.",
}
ink=[]
for r in hits:
    first=int(r['ink'].split()[0])
    if first in observations:
        ink.append(dict(**r,free_short_slants=0,visual=observations[first]))
assert len(ink)==len(observations)
save('ink.tsv',ink)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576), b''):h.update(chunk)
    return h.hexdigest()
records=[]
def record(ref,path,url,author,date,version,checksum,check=True):
    assert path.is_file(),path
    if check:assert digest(path)==checksum, path
    records.append(dict(ref=ref,local='../../../'+str(path.relative_to(ROOT)),original=url,
                 author_or_institution=author,retrieved=date,version=version,sha256=checksum,
                 validation='verified' if check else 'size and register'))
for base,fn,ref in [
    ('manuscript-shelf','ljs220.pdf','French'),('manuscript-shelf','ljs236.pdf','Latin'),
    ('recipe-parallels/targeted','G600006.html','Irish'),('recipe-parallels/german','LeidigFrauenheilkunde.pdf','German'),
    ('recipe-parallels/english','ingredients.pdf','English'),('translation/history3','deviribusherbaru00mace_djvu.txt','Macer')]:
    directory=A/base
    for r in C.rows(directory/'sources.tsv'):
        sub=r.get('local') or r.get('path') or r.get('local_path')
        if Path(sub).name!=fn: continue
        path=(ROOT if ref=='Macer' else directory)/sub
        record(ref,path,r.get('original_url') or r['url'],
             r.get('institution') or r.get('author_or_institution') or r.get('author_institution') or r['witness'],
             r.get('retrieved_utc') or r['retrieved'], r.get('version') or r['version_or_id'], r['sha256'])
        break
    else: raise ValueError(fn)

viewed={6,50,86,88,93,106,160,177,179,181}
archive={int(q['order']):q for q in C.rows(A/'dictionary/10-review/corpus/sources.csv')}
for s in sorted(books):
    p=photos[s]
    q=archive[s]
    path=ROOT/p['file']
    assert path.stat().st_size==int(p['bytes']) and q['sha256']==p['sha256']
    record(str(s),path,p['yale_original_url'],q['institution'],q['retrieved'],
        p['image_id']+' '+q['status'],p['sha256'],s in viewed)
save('sources.tsv',records)
