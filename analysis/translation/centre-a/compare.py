"""Check the frozen visual notes against the book's current whole locations and its proposed divisions."""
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
    if s not in (93,108):continue
    q=archive[s]
    path=ROOT/p['file']
    assert p['sha256']==q['sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    sources.append(dict(scan=s,folio='f'+p['yale_label'],local='../../../'+p['file'],
        original=p['yale_original_url'],institution=q['institution'],retrieved=q['retrieved'],
        image_id=p['image_id'],version=q['status'],sha256=q['sha256']))
assert len(sources)==2
C.save(HERE/'sources.tsv',sources)
photos={p['scan']:p for p in sources}
notes={int(r['ink_provisional']):r for r in C.rows(HERE/'initial.tsv') if r['ink_provisional'].isdecimal()}
assert len(notes)==18
locations=[r for r in C.rows(C.VIS/'locations.tsv') if int(r['ink']) in notes]
assert len(locations)==len(notes)
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv') if int(r['scan']) in photos}
held={int(r['ink']) for r in C.rows(C.VIS/'held.tsv') if int(r['scan']) in photos}
keys={r['code'] for r in C.rows(C.VIS/'key.tsv')}
lines=C.pages()
seq={}
for scan,row in ((93,3),(108,4)):
    line=next(l for l in lines[scan] if l and l[0].line==row)
    for i,m in enumerate(line):
        seq[m.ink]=(line[i-1] if i else None,m,line[i+1] if i+1<len(line) else None)
comparison=[]
for loc in locations:
    ink=int(loc['ink'])
    n=notes[ink]
    prior,m,following=seq[ink]
    w=words[m.word]
    assert loc['code']==m.base and loc['code'] in keys
    assert n['scan']==loc['scan'] and n['folio']==loc['folio']
    def gap(a,b):
        return b.box[0]-a.box[2] if a and b else ''
    comparison.append(dict(scan=m.scan,folio=n['folio'],row=m.line,ink=ink,word=m.word,
        aliases=loc['aliases'],part=loc['part'],box=loc['box'],read=n['group'],book=loc['code'],
        read_tip=n['tip'],book_tip=loc['variant'] or loc['return_variant'],
        read_slants=n['slants'],book_slants=loc['slants'],contact=loc['contact'],
        tentative=loc['tentative'],held=int(ink in held),before_read=n['preceding_space'],
        index_before=w['before'] if m.before else 'inside',index_after=w['after'] if m.after else 'inside',
        trial_before=prior.trial if prior else 'start',trial_after=m.trial,
        left_box_gap_px=gap(prior,m),right_box_gap_px=gap(m,following),
        note=loc['note'],local=photos[m.scan]['local'],original=photos[m.scan]['original'],
        reader=f'../../reading-book/index.html#{m.scan}/{ink}/{m.part or 0}'))
C.save(HERE/'comparison.tsv',comparison)
print('Base and slant agreement',sum(q['read']==q['book'] and q['read_slants']==q['book_slants'] for q in comparison),'of',len(comparison))
