"""Reproduce the book comparison and ordinary TIFF details from the root of the repository."""
from pathlib import Path
import sys
import hashlib
import subprocess
from base64 import b64encode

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
    if s not in (96,198): continue
    q=archive[s]
    path=ROOT/p['file']
    assert p['sha256']==q['sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    sources.append(dict(scan=s,folio='f'+p['yale_label'],local='../../../'+p['file'],
        original=p['yale_original_url'],institution=q['institution'],retrieved=q['retrieved'],
        image_id=p['image_id'],version=q['status'],sha256=q['sha256']))
assert len(sources)==2
C.save(HERE/'sources.tsv',sources)
photos={p['scan']:p for p in sources}
mapping={}
for first,last in [(198006008,198006012),(198007017,198007021),(198008026,198008029),(96001026,96001032)]:
    group=f'{first}–{str(last)[-3:]}'
    observed=[(i,r) for i,r in enumerate(C.rows(HERE/'initial.tsv'),2) if r['ink_range']==group]
    for ink in range(first,last+1):
        for part in ((1,2) if ink==198006009 else (0,)):
            k=(ink,part)
            if ink==96001031:
                mapping[k]=mapping[96001030,0]
            else:
                mapping[k]=observed.pop(0)
    assert not observed
def addr(r):
    return int(r['ink']),int(r['part'] or 0)
locs={addr(r):r for r in C.rows(C.VIS/'locations.tsv') if addr(r) in mapping}
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv') if int(r['scan']) in photos}
held={int(r['ink']) for r in C.rows(C.VIS/'held.tsv') if int(r['scan']) in photos}
keys={r['code'] for r in C.rows(C.VIS/'key.tsv')}
lines=C.pages()
seq={}
for scan,row in ((96,1),(198,6),(198,7),(198,8)):
    line=next(l for l in lines[scan] if l and l[0].line==row)
    for i,m in enumerate(line):
        seq[m.ink,m.part]=(line[i-1] if i else None,m,line[i+1] if i+1<len(line) else None)
comparison=[]
for k,(initial_line,n) in mapping.items():
    ink,part=k
    loc=locs[k]
    prior,m,following=seq[k]
    w=words[m.word]
    assert loc['code']==m.base and loc['code'] in keys
    assert n['scan']==loc['scan'] and n['folio']==loc['folio']
    def gap(a,b):
        return b.box[0]-a.box[2] if a and b else ''
    comparison.append(dict(scan=m.scan,folio=n['folio'],row=m.line,ink=ink,word=m.word,
        aliases=loc['aliases'],part=loc['part'],box=loc['box'],initial_line=initial_line,
        read=n['group'],book=loc['code'],read_tip=n['tip'],book_tip=loc['variant'] or loc['return_variant'],
        reading_scope='together 96001030–31' if ink in (96001030,96001031) else 'single',
        contact=loc['contact'],tentative=loc['tentative'],held=int(ink in held),
        index_before=w['before'] if m.before else 'inside',index_after=w['after'] if m.after else 'inside',
        trial_before=prior.trial if prior else 'start',trial_after=m.trial,
        left_box_gap_px=gap(prior,m),right_box_gap_px=gap(m,following),
        note=loc['note'],local=photos[m.scan]['local'],original=photos[m.scan]['original'],
        reader=f'../../reading-book/index.html#{m.scan}/{ink}/{part}'))
C.save(HERE/'comparison.tsv',comparison)
print('Mapped',len(mapping),'book positions to',len({r['initial_line'] for r in comparison}),'observations.')
# Unmodified native colour crops. Output photos carry no lettering or overlaid shapes.
photosets=[
 (96,1518,472,1537,503,9,'96001031 alone'),
 (96,1501,472,1537,505,9,'96001030 and 96001031 together'),
 (198,2110,712,2150,749,9,'198008028'),
 (198,1350,493,1675,710,2.7,'198006008–012 and 198007017–021'),
 (198,1984,625,2292,813,2.7,'198008026–029'),
 (96,1310,390,1660,581,2.7,'96001026–032'),
 (96,1810,400,2070,541,2.7,'Further along the first line')]
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Cups and raised loops</title>
<style>body{font:1rem/1.45 system-ui;margin:auto;max-width:70rem;padding:1rem;background:#fffdf7;color:#332419}main{display:flex;flex-wrap:wrap;gap:2rem}figure{margin:0;max-width:100%}img{max-width:100%;height:auto}figcaption{margin-bottom:.5rem}a{color:#623515}</style>
<h1>Cups and raised loops</h1><p>The first two photographs show the same hook with and without the preceding cup. Coordinates are in original pixels. The browser enlarges each unmarked crop.</p><main>''']
for s,x,y,r,b,scale,label in photosets:
    p=photos[s]
    crop=subprocess.check_output(['ffmpeg','-v','error','-y','-i',str(HERE/p['local']),'-vf',f'crop={r-x}:{b-y}:{x}:{y}','-frames:v','1','-c:v','png','-f','image2pipe','-'])
    html.append(f'''<figure><figcaption><b>{label}</b><br><a href="{p['local']}">{s} {p['folio']}</a> · <a href="{p['original']}">Yale</a><br>x{x}–{r} y{y}–{b}</figcaption>
<img src="data:image/png;base64,{b64encode(crop).decode()}" width="{round((r-x)*scale)}" alt="Original detail at {label}"></figure>''')
html.append('</main></html>')
(HERE/'inspection.html').write_text('\n'.join(html)+'\n')
