"""Generate a browsable, offline index from the four saved inventories."""
from pathlib import Path
import csv, hashlib, os
from html import escape

here = Path(__file__).resolve().parent
a = here.parent
greek = a/'medieval-plant-calibration/monkshood'
morgan = a/'medieval-plant-calibration-independent'
walters = a/'garda-languages/books'

def records(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def local(path, digest=None):
    assert path.is_file(),path
    if digest:
        with path.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==digest,path
    return escape(os.path.relpath(path.resolve(),here))

parts = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MS 408 · Four partial collections</title>
<style>
*{box-sizing:border-box}body{background:#fbf9f2;color:#1a332e;margin:auto;max-width:1280px;padding:0 4vw 7vh;font:16px/1.5 system-ui,sans-serif}
h1,h2{font:normal clamp(27px,4vw,48px)/1.1 Georgia,serif;margin:1.1em 0 .4em}h2{font-size:30px}
nav{display:flex;position:sticky;top:0;padding:13px 10px;justify-content:space-around;flex-wrap:wrap;gap:6px 12px;background:#173d35;color:#fff8e9;font-weight:600;font-size:14px}
a{color:inherit;text-underline-offset:3px}a:hover{color:#ae502c}nav a:hover{color:#ffda8b}
section{scroll-margin-top:85px}p{max-width:820px}div{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(40%,170px),1fr));gap:15px 11px}
figure{margin:0;font-size:13px}img{background:#eeeadd;width:100%;height:clamp(170px,20vw,240px);object-fit:contain;display:block;margin-bottom:5px}
figcaption{display:flex;justify-content:space-between;gap:5px;flex-wrap:wrap}
</style><body><h1>Four partial collections</h1>
<p>Choose a picture for the full file saved here. “Source” opens the corresponding image online.
The first three sets contain plant illustrations, often cropped. A gap in these files says nothing about whether a leaf survives in the manuscript.</p>
<nav><a href="index.html#order">Page comparison</a><a href="#vienna">Vienna</a><a href="#naples">Naples</a><a href="#morgan">Morgan</a><a href="#amiens">Amiens</a></nav>''']

def section(anchor, title, note, url, catalogue, register, entries):
    print(anchor,len(entries))
    parts.append(f'<section id="{anchor}"><h2>{title}</h2><p>{len(entries)} pictures. {note}</p><p><a href="{escape(url)}">Online catalogue</a> · <a href="{catalogue}">Saved catalogue</a> · <a href="{local(register)}">Inventory with checksums</a></p><div>')
    for location,filename,source in entries:
        label=escape(location)
        parts.append(f'<figure><a href="{filename}"><img loading="lazy" src="{filename}" alt="{label}"></a><figcaption>{label}<a href="{escape(source)}">Source</a></figcaption></figure>')
    parts.append('</div></section>')

for key,anchor,title in [('jac','vienna','Vienna · Juliana Anicia Codex'),('nap','naples','Naples · Codex Neapolitanus')]:
    reg=greek/'purdue.csv'
    rows=[r for r in records(reg) if r['book']==key]
    entries=[(r['location'],local(greek/r['file'],r['sha256']),r['url']) for r in rows if r['status']=='ok']
    meta=next(r for r in records(greek/'sources.csv') if r['file']=='originals/'+key+'.html')
    note=f'{len(rows)-len(entries)} entries lack an image in the source index.'
    if key=='nap':note+=' L and R indicate the left and right pictures.'
    section(anchor,title,note,meta['url'],local(greek/meta['file'],meta['sha256']),reg,entries)

reg=morgan/'sources.csv'
rows=records(reg)
meta=next(r for r in rows if r['path']=='originals/m652.html')
entries=[(r['location'].strip(),local(morgan/r['path'],r['sha256']),r['url']) for r in rows if r['path'].startswith('originals/m652_') and r['path'].endswith('.jpg')]
section('morgan','Morgan · M.652','The pictures jump from f. 199v to f. 243r.',meta['url'],local(morgan/meta['path'],meta['sha256']),reg,entries)

reg=walters/'amiens.csv'
entries=[(r['location'],local(walters/r['file'],r['sha256']),r['original']) for r in records(reg) if r['sha256']]
section('amiens','Amiens · Walters W.262','We had the twelve calendar rectos and two views of the front of the book. The other 283 images were unavailable locally.','https://www.thedigitalwalters.org/Data/WaltersManuscripts/html/W262/description.html',local(a/'route-hands/north/full.html','9270f76c85a2a9e7a32ce712d73eda27114faf228d14f1d99ad98b4184cfbe78'),reg,entries)
(here/'collections.html').write_text('\n'.join(parts+['</body></html>']))
