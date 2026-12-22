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
    if s != 134: continue
    q=archive[s]
    path=ROOT/p['file']
    assert p['sha256']==q['sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    sources.append(dict(scan=s,folio='f'+p['yale_label'],local='../../../'+p['file'],
        original=p['yale_original_url'],institution=q['institution'],retrieved=q['retrieved'],
        image_id=p['image_id'],version=q['status'],sha256=q['sha256']))
assert len(sources)==1
C.save(HERE/'sources.tsv',sources)
photos={p['scan']:p for p in sources}
mapping={27:'A',28:'B',45:'C',54:'D'}
observed={(r['region'],int(r['order'])):(i,r) for i,r in enumerate(C.rows(HERE/'initial.tsv'),2)}
def in_scope(r):
    s,seg=int(r['scan']),int(r['segment'])
    return s==134 and (seg in (26,27,28,29,44,45,46,53,54,55) or r['word'] in ('13400904','13400103'))
locs=[r for r in C.rows(C.VIS/'locations.tsv') if in_scope(r)]
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv') if int(r['scan']) in photos}
held={int(r['ink']) for r in C.rows(C.VIS/'held.tsv') if int(r['scan']) in photos}
keys={r['code'] for r in C.rows(C.VIS/'key.tsv')}
lines=C.pages()[134]
seq={}
for line in lines:
    for i,m in enumerate(line):
        seq[m.ink,m.part]=(line[i-1] if i else None,m)
comparison=[]
p=photos[134]
for loc in locs:
    ink,part=int(loc['ink']),int(loc['part'] or 0)
    prior,m=seq[ink,part]
    w=words[m.word]
    assert (loc['code'] or '?')==m.base and (not loc['code'] or loc['code'] in keys)
    region=mapping.get(int(loc['segment']),'')
    initial_line,n=observed.pop((region,ink%1000)) if region else ('',{})
    if n:
        assert n['scan']==loc['scan'] and 'f'+n['folio']==loc['folio']
        assert ' '.join(n[k] for k in ('x0','y0','x1','y1')) == w['box']
    comparison.append(dict(scan=m.scan,folio=p['folio'],region=region,segment=loc['segment'],ink=ink,word=m.word,
        aliases=loc['aliases'],part=loc['part'],box=loc['box'],word_box=w['box'],word_rotation=w['rotation'],
        initial_line=initial_line,read=n.get('group',''),book=loc['code'],book_tip=loc['variant'] or loc['return_variant'],
        slants=loc['slants'],contact=loc['contact'],tentative=loc['tentative'],held=int(ink in held),
        index_before=w['before'] if m.before else 'inside',index_after=w['after'] if m.after else 'inside',
        trial_before=prior.trial if prior else 'start',trial_after=m.trial,
        note=loc['note'],local=p['local'],original=p['original'],
        reader=f'../../reading-book/index.html#134/{ink}/{part}'))
assert not observed
C.save(HERE/'comparison.tsv',comparison)
print('Mapped',len(comparison),'positions including context.')
# Save native colour crops. Orient and enlarge each in CSS without overwriting pixels.
details=[
 ('A',134027001,1406,459,249,191,0,2.1),
 ('B',134028001,1681,447,227,196,0,2.1),
 ('C',134045001,2300,1518,187,259,-90,2.1),
 ('D',134054001,979,1137,195,191,51,2.0)]
context=[
 ('Above the outer arc',134027001,953,187,1457,670,0,0.83),
 ('C with neighbours',134045001,2100,1260,616,585,-90,1.3),
 ('D with neighbours',134054001,736,812,762,758,51,1.0),
 ('D and the writing above the star',134009017,715,952,429,462,58,1.6)]
import math
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Four short labels on f73v</title>
<style>body{font:1rem/1.45 system-ui;margin:auto;max-width:76rem;padding:1rem;background:#fffdf7;color:#332419}main{display:flex;flex-wrap:wrap;gap:1.75rem}figure{margin:0;max-width:100%}div{width:100%;display:grid;place-items:center;overflow:hidden}img{grid-area:1/1}figcaption{margin-bottom:.4rem}a{color:#623515}</style>
<h1>Four short labels on f73v</h1><p>Scan 134 · Yale University Library, Beinecke MS 408. Coordinates refer to the unrotated original. The browser turns C anticlockwise and D clockwise. Arc comparisons were selected after consulting the book.</p>''',
 f'<p><a href="{p["local"]}">Original TIFF</a> · <a href="{p["original"]}">Yale photograph</a> · <a href="comparison.tsv">Locations and observations</a></p>']
for section,views in [('The four labels',details),('Figures and neighbouring writing',context)]:
    html.append(f'<h2>{section}</h2><main>')
    for name,ink,x,y,w,h,ang,z in views:
        crop=subprocess.check_output(['ffmpeg','-v','error','-i',str(HERE/p['local']),'-vf',f'crop={w}:{h}:{x}:{y}','-frames:v','1','-c:v','png','-f','image2pipe','-'])
        assert int.from_bytes(crop[16:20],'big')==w and int.from_bytes(crop[20:24],'big')==h
        c,s=abs(math.cos(math.radians(ang))),abs(math.sin(math.radians(ang)))
        W,H=w*c+h*s,w*s+h*c
        html.append(f'<figure style="width:{W*z:.1f}px"><figcaption><b>{name}</b> · <a href="../../reading-book/index.html#134/{ink}/0">{ink}</a><br>x{x}–{x+w} y{y}–{y+h} · {ang}°</figcaption><div style="aspect-ratio:{W/H:.5f};grid-template-columns:100%;grid-template-rows:100%"><img alt="{name}" style="width:{w/W*100:.5f}%;transform:rotate({ang}deg)" src="data:image/png;base64,{b64encode(crop).decode()}"></div></figure>')
    html.append('</main>')
html.append('</html>')
(HERE/'photos.html').write_text('\n'.join(html))
