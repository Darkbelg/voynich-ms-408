"""Regenerate the later mapping and photo details without changing the saved readings."""
from pathlib import Path
import sys,hashlib,subprocess
from base64 import b64encode
from collections import defaultdict

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import corpus as C
for line in (here/'initial.sha256').read_text().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
photo=next(r for r in C.rows(C.ROOT/'index.csv') if r['order']=='191')
provenance=next(r for r in C.rows(C.ROOT/'analysis/dictionary/10-review/corpus/sources.csv') if r['order']=='191')
assert hashlib.sha256((C.ROOT/photo['file']).read_bytes()).hexdigest()==photo['sha256']==provenance['sha256']
source=dict(local='../../../'+photo['file'],yale=photo['yale_original_url'])
initial=defaultdict(list)
for i,r in enumerate(C.rows(here/'initial.tsv'),2):initial[r['row']].append((i,r))
names={14:'Above',15:'A',16:'B',17:'B-short',18:'C',19:'D'}
limits={14:36,15:30,16:37,18:32,19:30}
rows=[r for r in C.rows(C.VIS/'locations.tsv') if r['scan']=='191' and 12<=int(r['segment'])<=21]
words={int(r['word']):r for r in C.rows(C.VIS/'words.tsv') if r['scan']=='191'}
held={int(r['ink']) for r in C.rows(C.VIS/'held.tsv') if r['scan']=='191'}
keys={r['code'] for r in C.rows(C.VIS/'key.tsv')}
lines=C.pages()[191]
lookup={}
for line in lines:
    for j,m in enumerate(line):
        lookup[m.ink,m.part]=(line[j-1] if j else None,m,line[j+1] if j<len(line)-1 else None)
byseg=defaultdict(list)
for r in rows:
    seg=int(r['segment'])
    byseg[seg].append(r)
def reader(r):
    return '../../reading-book/index.html#191/'+r['ink']+'/'+(r['part'] or '0')
marker={13:'pale 187 855 300 1000',16:'red 207 1052 322 1140',18:'pale 212 1202 313 1324',21:'red 248 1336 342 1479'}
contexts=[]
for seg in range(12,22):
    a,b=byseg[seg][0],byseg[seg][-1]
    m=lookup[int(b['ink']),int(b['part'] or 0)][1]
    contexts.append(dict(scan=191,folio='f107r',segment=seg,row=names.get(seg,'context'),marker_color_and_box=marker.get(seg,''),
        start=a['ink'],aliases=a['aliases'],start_box=a['box'],start_note=a['note'],end=b['ink'],end_box=b['box'],trial_after=m.trial,
        first_link=reader(a),last_link=reader(b),**source))
C.save(here/'rows.tsv',contexts)
comparison=[]
for seg,limit in limits.items():
    label=names[seg]
    target=[b for b in byseg[seg] if int(b['ink'])%1000>=limit]
    for lineno,r in initial[label]:
        for obs in r['group'].split() if not r['group'].startswith('G57 G8') or r['group'].split()[-1].startswith('G63') else [r['group']]:
            b=target.pop(0)
            ink=int(b['ink'])
            part=int(b['part'] or 0)
            prior,m,nxt=lookup[ink,part]
            assert m.base==b['code'] and m.base in keys
            if ' ' in obs:
                assert m.base=='G13' and b['slants']==r['slant_count']
            w=words[m.word]
            comparison.append(dict(scan=191,folio='f107r',row=label,initial_line=lineno,reading=obs,segment=seg,word=m.word,
                ink=ink,aliases=b['aliases'],part=b['part'],book=b['code'],tip=b['variant'],slants=b['slants'],
                return_variant=b['return_variant'],contact=b['contact'],tentative=b['tentative'],held=int(ink in held),box=b['box'],
                word_box=w['box'],before=w['before'] if m.before else 'inside',after=w['after'] if m.after else 'inside',
                gap_after=nxt.box[0]-m.box[2] if nxt else '',trial_after=m.trial,note=b['note'],reader=reader(b),**source))
    assert not target
assert len({(r['ink'],r['part']) for r in comparison})==len(comparison)
C.save(here/'mapping.tsv',comparison)
print(len(comparison),'matched locations,',len(contexts),'context rows')
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>MS 408 f107r</title>
<style>body{font:1rem/1.5 system-ui;background:#fffdf6;color:#30251e;margin:auto;padding:1rem;max-width:86rem}a{color:#6b3927}figure{margin:0 auto 2rem}img{width:100%;height:auto}figcaption{padding:.75rem 0}figure:first-of-type{overflow:auto}figure:first-of-type img{min-width:1060px}</style>
<h1>Margin stars and returns on f107r</h1><p>Scan 191 · Ordinary colour photograph from Yale University Library. The top image shows the continuous band. Details below use the original pixels enlarged by the browser.</p>''',
 f'<p><a href="{source["local"]}">TIFF</a> · <a href="{source["yale"]}">Yale photograph</a> · <a href="mapping.tsv">Position mapping</a> · <a href="rows.tsv">Markers and rows</a></p>']
for name,x,y,w,h in [
    ('Context',138,805,2252,663),
    ('Left margin',153,823,870,650),
    ('Rows 14 through 16',1630,903,700,269),
    ('Rows 18 and 19',1560,1144,811,210)]:
    data=subprocess.check_output(['ffmpeg','-v','error','-i',str(C.ROOT/photo['file']),'-vf',f'crop={w}:{h}:{x}:{y}','-frames:v','1','-c:v','png','-f','image2pipe','-'])
    assert int.from_bytes(data[16:20],'big')==w and int.from_bytes(data[20:24],'big')==h
    html.append(f'<figure><figcaption>{name} · x{x}–{x+w} y{y}–{y+h}</figcaption><img alt="{name}" src="data:image/png;base64,{b64encode(data).decode()}"></figure>')
html.append('</html>')
(here/'photos.html').write_text('\n'.join(html))
