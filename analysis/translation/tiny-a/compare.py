"""Publish original scan boxes, position links and outward views. No edits to the book."""
from pathlib import Path
import csv
import json
import subprocess as sp
from orient import ANGLES, BASE, SCAN, make
from html import escape
import hashlib
import re

root = BASE.parents[2]
current = root/'analysis/dictionary/10-review/visual/symbols/current'
with (root/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
    source = next(r for r in csv.DictReader(f) if r['order']=='124')
source['file'] = '../../../'+source['file']
assert hashlib.sha256(SCAN.read_bytes()).hexdigest()==source['sha256']
with (BASE/'source.tsv').open('w') as f:
    out = csv.DictWriter(f, fieldnames=source, delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerow(source)
with (current/'locations.tsv').open() as f:
    loc = {int(r['ink']):r for r in csv.DictReader(f, delimiter='\t') if r['scan']=='124' and r['panels']=='3'}
with (current/'words.tsv').open() as f:
    runs = {r['word']:r for r in csv.DictReader(f,delimiter='\t') if r['scan']=='124'}
marks = {}
for value in sp.check_output(['node','analysis/parallel/inventory.cjs','--mode','forms','124'],cwd=root,text=True).splitlines():
    p = json.loads(value)
    if 3 in p['panels']:
        marks[p['id']]=p
html=['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eight radial inscriptions · f68v</title>
<link rel="stylesheet" href="../../font/forms.css">
<style>body{font:17px/1.5 system-ui;color:#222822;background:#fffdf6;margin:auto;padding:1rem;max-width:900px}
a{color:#125966}img{width:100%;display:block}h1,h2{font-family:Georgia,serif}
section{margin:2rem auto} .run{display:inline-block;margin-right:1rem;white-space:nowrap}
.sign{font:400 2.8rem/1.5 "MS 408 Forms";text-rendering:geometricPrecision;color:#29241c;text-decoration:none}
.sign:hover,.sign:focus{background:#ffdfab}small{display:block;color:#544c41}</style>
<main><h1>Eight radial inscriptions on f68v</h1>
<p>Scan 124, right panel. The centre of the wheel is on the left in each view.
Select a sign for its position in the visual book. The forms and spacing proposals shown below each photograph
are the book’s, with G13 kept whole. The numbered links in the notes describe the independent readings.</p>
<p><a href="../../../images/124_68v_1006197.tif">Local TIFF</a> ·
<a href="https://collections.library.yale.edu/download/tiff/1006197">Yale</a> ·
<a href="README.md">Observations</a> · <a href="first-pass.md">First pass</a></p>''']
with (BASE/'locations.tsv').open('w') as f:
    out = csv.writer(f, delimiter='\t',lineterminator='\n')
    out.writerow(['view','view_direction_degrees','scan','folio','segment','word','ink','aliases','part','code','variant','slants','return_variant','contact','tentative','box','panels','note','status','indexed_gap_after_run'])
    for (name,angle),seg,count in zip(ANGLES.items(),[62,55,56,57,58,59,60,61],[7,7,7,7,7,7,6,9]):
        make(name,angle)
        start = 124000001+seg*1000
        site = f'../../parallel/index.html#124/3/{start}'
        html.append(f'<section id="{name}"><h2><a href="{site}">{name} · {start}–{start+count-1}</a></h2>')
        html.append(f'<img src="{name}.png" alt="Radial inscription {seg} facing outward"><div class="run">')
        active = None
        for ink in range(start,start+count):
            m, row = marks[ink], loc[ink]
            assert m['code']==(row['code'] or None) and m['box']==list(map(int,row['box'].split()))
            assert row['segment']==str(seg)
            out.writerow([name,angle,*row.values(),runs[row['word']]['after']])
            if active and active != m['word']:
                html.append('</div><div class="run">')
            active = m['word']
            glyph = escape(m.get('formToken') or m['token']) if m['code'] else f'[{ink} open]'
            title = f"{ink} · {m['variant'] or m['code'] or 'open'} · {row['box']}"
            style = 'sign' if m['code'] else 'held'
            html.append(f'<a class="{style}" href="../../parallel/index.html#124/3/{ink}" title="{title}">{glyph}</a>')
        html.append(f'</div><small>View direction {angle} degrees clockwise from right</small></section>')
html.append('</main></html>')
(BASE/'index.html').write_text(''.join(html))
for filename in ('index.html','first-pass.md','README.md'):
    paths = re.findall(r'(?:href="|src="|\]\()([^"\)\n#]+)',(BASE/filename).read_text())
    for path in paths:
        if not path.startswith('https://'):
            assert (BASE/path).is_file(),path
print("Verified scan digest, eight views, inventory positions and local links.")
