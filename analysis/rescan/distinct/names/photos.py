"""Generate a portable comparison sheet directly from the registered Yale photographs."""
from pathlib import Path
import base64,csv,hashlib,html,io,subprocess,tempfile
h=Path(__file__).resolve().parent
a=h.parents[2]
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(file,rows):
    with (h/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def hashed(p):
    x=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024**2),b''):x.update(chunk)
    return x.hexdigest()
def b64(p):return base64.b64encode(p.read_bytes()).decode()
raw=subprocess.check_output(['node',a/'rescan/shared/inventory.cjs'],text=True)
words={}
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
    words.setdefault(m[2],[]).append(m)
runs={r['word']:r for r in read(a/'dictionary/10-review/visual/symbols/current/words.tsv')}
ledger={int(r['scan']):r for r in read(a/'rescan/shared/sources.tsv')}
used={46,66,78,80,85,88,113,115,124,127,130,144,146,149,155,162,163,175,176,180,181,189,191,200}
prior={int(r['scan']):r['retrieved'] for r in read(h/'../trace/sources.tsv')}
sources=[]
for n in sorted(used):
    r=ledger[n]
    r['local']='../'+r['local']
    if n==155:r['retrieved']='2026-12-25'
    if n in prior:r['retrieved']=prior[n]
    assert hashed(h/r['local'])==r['sha256']
    sources.append(r)
bl=read(a/'herbal-index/sources.tsv')[405]
extra=[(bl['original'],bl['url'],bl['sha256'],bl['version_or_location'])]
sl=read(a/'manuscript-shelf/sources.tsv')
for n in [4298,4308]:
    r=sl[n-2]
    extra.append(('analysis/manuscript-shelf/'+r['local'],r['original_url'],r['sha256'],r['version']))
for path,url,sha,ver in extra:
    assert hashed(a.parent/path)==sha
    sources.append(dict(scan='',local='../../../../'+path,original=url,sha256=sha,institution='British Library',retrieved='2026-12-25',version=ver))
save('sources.tsv',sources)
crops=[]
def image(n,b,desc,ink='',line='',angle=0,large=False):
    r=ledger[int(n)]
    x1,y1,x2,y2=map(int,b.split())
    x,y=max(0,x1-88),max(0,y1-64)
    w,ht=x2-x+88,y2-y+64
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)/'c.jpg'
        subprocess.run(['vips','crop',h/r['local'],str(tmp)+'[Q=95,strip]',*map(str,(x,y,w,ht))],check=True)
        dat=b64(tmp)
    crops.append(dict(site=desc,scan=n,ink=ink,box=b,crop=f'{x} {y} {w} {ht}',counterclockwise=angle))
    style=f'--x:{100*(x1-x)/w:.3f}%;--y:{100*(y1-y)/ht:.3f}%;--w:{100*(x2-x1)/w:.3f}%;--h:{100*(y2-y1)/ht:.3f}%;--ratio:{w}/{ht};--angle:{-angle}deg'
    link=f'<a href="{r["local"]}">TIFF</a> · <a href="{r["original"]}">Yale</a>'
    cls='wide' if large else ''
    return f"""<figure class="{cls}"><figcaption>{desc}</figcaption><div class="plate"><div class="focus" style="{style}"><img alt="{desc}, scan {n}" src="data:image/jpeg;base64,{dat}"><i></i></div></div><div class="small">{ink.split()[0]} · {link}</div><p>{line}</p></figure>"""
rows=read(h/'windows.tsv')
sites=[r for r in rows if r['extent']=='whole']
assert len(sites)==27
capt={r['drawing']:r['run'] for r in read(h/'../trace/captions.tsv') if r['anchor_run']}
notes={
'F081':('f44v','Poppy?','The two striped heads on f44v have little discs on top. Poppy depends on that separate identification. Check the first oval on f99r. Its top is open and there is a small spur on the right.'),
'F069':('f33v','Plant with two blue heads','Compare the double curl followed by two pocket and hook pairs. On f101v1 the writing falls between roots on the first line of a paragraph.'),
'F058':('f39v','Plant with two flower clusters','Look at the high left tip over the two shafts. Compare the last eye on f89v2 with the dark tip on f39v. The zodiac examples are isolated inscriptions.'),
'F101':('f40v','Plant on a page with two drawings','The first pocket may be a ring on f79v. The gap after the hooked foot is often the largest internal gap. The text alone does not choose between the two drawings.'),
'F224':('f57r','Plant with divided leaves','The book groups these five positions alike. Readers count two low cups after the shaft beside the small plant and three in the plant account. The circular band may have a second shaft.')}
lab={'13000704':'f71v · pale Taurus','13008201':'f72r2 · Gemini','12705801':'f70v2 · Pisces','18000107':'f101v1','15501401':'f85r'}
labels={'F081':'One conditional gloss','F069':'Starts of lines','F058':'Ends of lines and zodiac','F101':'A recurring pair of pairs','F224':'A different cup count'}
def card(r):
    w=r['runs']
    title=lab.get(w,r['folio'])
    tag='Caption' if w==capt[r['name']] else 'Plant account' if title==r['assigned_panel'] else ('Row '+r['line'] if r['line'] else 'Inscription')
    signs=''.join(m[13] for m in words[w])
    assert '?' not in signs or w=='12401405' and words[w][1][9]=='G7u'
    return image(r['scan'],r['box'],f'{title} · {tag}',r['ink'],f'<span class="ink">{signs}</span>',int(runs[w]['rotation']))
body=''
buttons=''
for i,(f,title,note) in notes.items():
    rs=sorted([r for r in sites if r['name']==i],key=lambda r:0 if r['runs']==capt[i] else 1 if r['folio']==f else 2)
    buttons+=f'<a href="#{i}">{i} · {f}</a>'
    body+=f'<section id="{i}"><small>{i} / {labels[i]}</small><h2>{title}</h2><p>{note}</p><div class="grid">'+''.join(map(card,rs))+'</div></section>'
more=[
(149,'1595 2662 1729 2740','f82r · beside wavy lines','149106001','F069 with an additional pocket and a faint tail.',0),
(130,'3283 1128 3388 1211','f71v–72r · above the red bull','130074001','F101 with a separate final descent beside the diagonal.',33),
(176,'405 712 599 801','f99v · vessel V23','176101001','F058 plus an unresolved mark under red paint.'),
(176,'1354 301 1592 377','f99v · F098','176004001','F069 with a possible final curl, if both sides of the stem are read together.'),
(78,'712 2669 937 2770','f39v · start of line 10','78010001','The same six positions cross two gaps. The curl may begin the next group.'),
(78,'1918 452 2075 523','f39v · line 2','78002034','F101 requires taking the end of one group and the start of the next.')]
buttons+='<a href="#more">Endings</a><a href="#stars">Stars</a>'
body+='<section id="more"><small>Beyond whole groups</small><h2>Does a name gain a curl?</h2><p>The first two additions are visible. The third is open. The last three details show what has to change to connect the upper band on f99v to f39v.</p><div class="grid">'+''.join(image(*q) for q in more)+'</div></section>'
stars=[(162,'2501 1231 2666 1304','f88v · F019','162109001','Two short slants after the arch leg.'),(189,'615 1198 774 1255','f106r · row 16','189016006','Both readers counted one free slant here.'),(189,'391 1942 548 2006','f106r · row 28','189028001','Two free slants. Seven groups intervene before F101.'),(191,'1540 762 1715 818','f107r · row 11, first','191011030','Two free slants.'),(191,'1888 730 2059 805','f107r · row 11, second','191011037','Two free slants, immediately before F058.'),(191,'456 2963 605 3025','f107r · row 47','191047001','One fewer visible stroke. A broken arch is possible.')]
body+='<section id="stars"><small>Another possible reference</small><h2>What repeats beside two names?</h2><p>Compare the short strokes between the arch and the returning bowl. Only two of four starred passages give a close match to F019.</p><div class="grid">'+''.join(image(*q) for q in stars)+'</div></section>'
save('crops.tsv',crops)
page=(h/'sheet.template').read_text().replace('FONTDATA',b64(a/'font/MS408Forms.ttf')).replace('SECTIONS',body).replace('BUTTONS',buttons)
(h/'index.html').write_text(page)
