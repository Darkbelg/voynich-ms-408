"""Reproduce the ordinary photo and current location checks."""
from pathlib import Path
import sys
import hashlib

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as C
A=HERE.parents[1]
ROOT=A.parent
for r in (HERE/'initial.sha256').read_text().splitlines():
    digest,name=r.split()
    assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest
archive={int(r['order']):r for r in C.rows(A/'dictionary/10-review/corpus/sources.csv')}
sources=[]
for p in C.rows(ROOT/'index.csv'):
    s=int(p['order'])
    if s not in (178,179,180): continue
    q=archive[s]
    path=ROOT/p['file']
    assert p['sha256']==q['sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    sources.append(dict(scan=s,folio='f101r' if s==178 else 'f101v',local='../../../'+p['file'],
        original=p['yale_original_url'],institution=q['institution'],retrieved=q['retrieved'],
        image_id=p['image_id'],version=q['status'],sha256=q['sha256']))
assert len(sources)==3
C.save(HERE/'sources.tsv',sources)
photos={p['scan']:p for p in sources}
notes=list(C.rows(HERE/'initial.tsv'))
def original(ink):
    if 179101001<=ink<=179101007:return ink-179101001
    if 179102001<=ink<=179102006:return 7
    if 179103001<=ink<=179103004:return 8
    if 178010001<=ink<=178010005:return 11
    if 178010006<=ink<=178010009:return 12
    if 178010010<=ink<=178010014:return 13
    return None

def in_scope(r):
    s,seg=int(r['scan']),int(r['segment'])
    return (s==179 and 101<=seg<=106) or (s==180 and 101<=seg<=105) or (s==178 and seg==10 and int(r['ink'])<=178010019)
def overlaps(box,area):
    a,b,c,d=map(int,box.split())
    x,y,u,v=area
    return x<c and a<u and b<v and y<d

targets=[]
for r in C.rows(C.VIS/'locations.tsv'):
    if int(r['scan'])==178 and overlaps(r['box'],(3186,1064,3789,1749)):
        raise ValueError(f'Check new location in target {r["ink"]}')
    if in_scope(r):targets.append(r)
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv') if int(r['scan']) in photos}
held={int(r['ink']) for r in C.rows(C.VIS/'held.tsv') if int(r['scan']) in photos}
keys={r['code'] for r in C.rows(C.VIS/'key.tsv')}
lines=C.pages()
seq={}
for scan in photos:
    for line in lines[scan]:
        for i,m in enumerate(line):
            seq[m.ink,m.part]=(line[i-1] if i else None,m,line[i+1] if i+1<len(line) else None)
comparison=[]
for loc in targets:
    ink,part=int(loc['ink']),int(loc['part'] or 0)
    prior,m,following=seq[ink,part]
    w=words[m.word]
    assert (loc['code'] or '?')==m.base and (not loc['code'] or loc['code'] in keys)
    def gap(a,b):
        return b.box[0]-a.box[2] if a and b else ''
    i=original(ink)
    n=notes[i] if i is not None else {}
    p=photos[m.scan]
    comparison.append(dict(scan=m.scan,folio=p['folio'],segment=loc['segment'],ink=ink,word=m.word,
        aliases=loc['aliases'],part=loc['part'],box=loc['box'],initial_line=i+2 if n else '',
        read=n.get('group',''),book=loc['code'],book_tip=loc['variant'] or loc['return_variant'],
        slants=loc['slants'],contact=loc['contact'],tentative=loc['tentative'],held=int(ink in held),
        index_before=w['before'] if m.before else 'inside',index_after=w['after'] if m.after else 'inside',
        trial_before=prior.trial if prior else 'start',trial_after=m.trial,
        left_box_gap_px=gap(prior,m),right_box_gap_px=gap(m,following),
        note=loc['note'],local=p['local'],original=p['original'],
        reader=f'../../reading-book/index.html#{m.scan}/{ink}/{part}'))
C.save(HERE/'comparison.tsv',comparison)
print('Mapped',len(comparison),'positions including context.')
