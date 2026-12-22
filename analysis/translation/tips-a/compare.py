"""Reproduce the four photographic comparisons from local sources. Requires Python, vips, Node."""
import csv
import hashlib
from html import escape
import json
from pathlib import Path
import math
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
A = ROOT / 'analysis'
V = A / 'dictionary/10-review/visual'
C = V / 'symbols/current'
B = A / 'parallel'
COORD = A / 'sky/scan-126/crops/coordinates.csv'
SOURCE = A / 'dictionary/10-review/corpus/sources.csv'


def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def linked(path):
    import os
    return os.path.relpath(path, HERE)


# Spoke, book run and centre of display in original pixels, clockwise degrees.
targets = [
    (28, 12607801, 1731, 1157, -70),
    (1, 12605101, 1819, 1080, -78),
    (2, 12605201, 1957, 1150, -90),
    (15, 12606501, 2114, 2322, 114),
]
obs = {
    28: [
        ('G75', 'Right edge descends below the low pocket.'),
        ('G3b', 'Left triangular return around light centre. Right oval looks closed.'),
        ('G87', 'Ring with weak lower right rim.'),
        ('G63', 'Fine attached rise, free left hook, projecting foot. I cannot resolve two lobes.'),
        ('G75 or G57', 'Separate pocket. Faint downward taper favours G75.'),
    ],
    1: [
        ('G87', 'Closed oval.'),
        ('G296', 'Opens to the right.'),
        ('G296?', 'Narrow low patch. Opening uncertain.'),
        ('G296 or G63', 'Cup below and slightly left of a raised curl. Its attachment remains unclear.'),
        ('G75? or G57?', 'The curl falls within this box. A shared bar over two further cups is uncertain.'),
    ],
    2: [
        ('G75', 'The edge descends and tapers.'),
        ('G3b', 'Left triangular return. Right arch looks open at the base.'),
        ('G87', 'One ring.'),
        ('G64? or G63?', 'Upper eye above a rounded dark lobe. The lower right edge appears open.'),
        ('G75?', 'A second pocket continues down on the right. No independent hook clear here.'),
    ],
    15: [
        ('G63? or extended cup', 'First angled body. Its rising line projects into the next box.'),
        ('Unresolved overlap', 'I found no independent second cup here. Box spans part of each neighbour.'),
        ('G57?', 'Pale gap below an arch. Possible short right leg.'),
        ('G63', 'Dark foot with a fine rising line.'),
        ('G57? or G75?', 'Dark pocket and short leg, faint possible extension.'),
        ('G64?', 'Attached high eye. Lower lobe open or weak. A marked arch also possible.'),
        ('G57 or G75', 'Separate pocket. Downward extension too weak to settle the length.'),
    ],
}
assert digest(HERE/'first-pass.md') == '8c72829eb9887cd514d09bfede7c4ad92a47d9076ac00f37d56a039a029e23c2'
src = next(r for r in rows(SOURCE) if r['order']=='126')
tif = ROOT / src['file']
assert digest(tif) == src['sha256']
idx = next(r for r in rows(ROOT/'index.csv') if r['order']=='126')
assert all(src[k]==v for k,v in idx.items())
crops = {r['file']:r for r in rows(COORD)}
marks = [json.loads(line) for line in subprocess.check_output(
    ['node',B/'inventory.cjs','--mode','forms','126'], text=True).splitlines()]
loc = {int(r['ink']):r for r in rows(C/'locations.tsv') if r['scan']=='126'}
runs = {int(r['word']):r for r in rows(C/'words.tsv') if r['scan']=='126'}
held = {int(r['ink']) for r in rows(C/'held.tsv') if r['scan']=='126'}
outside = {int(r['ink']) for r in rows(B/'outside.csv') if r['scan']=='126'}
keys = {r['code']:r['symbol'] for r in rows(C/'key.tsv')}
files = [tif, ROOT/'index.csv', SOURCE, COORD, B/'inventory.cjs', B/'viewer.js', B/'data/126.js',
         A/'font/forms.css', A/'font/MS408Forms.ttf', HERE/'first-pass.md']
files += [V/'reader-guide'/f for f in ('definitions.tsv','key.png','variants.png')]
files += [C/f for f in ('locations.tsv','words.tsv','held.tsv','key.tsv')]
parts = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Four spoke ends on f69v</title><link rel="stylesheet" href="../../font/forms.css">
<style>
body{max-width:1080px;padding:1rem;margin:auto;font:1rem/1.45 system-ui;color:#192f31;background:#fffefa}
a{color:#095b72}h1,h2{font-family:Georgia,serif}h2{border-top:1px solid #989888;padding-top:1rem}
.pictures{display:grid;grid-template-columns:30% 69%;gap:1%;align-items:center}
svg{width:100%;display:block}polygon{stroke:#026278;stroke-width:1;fill:none;display:none}
table{width:100%;border-collapse:collapse;font-size:.95rem;text-align:left}th,td{padding:5px 8px;border-bottom:1px solid #ddd}
tr:hover,tr:focus-within{background:#e8f4f2}.wide{overflow:auto}
.sign{font:400 2.7rem/1 "MS 408 Forms";text-rendering:geometricPrecision;vertical-align:middle}
@media(max-width:600px){.pictures{display:block}.context{width:50%}table{font-size:.85rem}}
''' + ''.join(f'article:has(tr.r{i}:is(:hover,:focus-within)) polygon.p{i}'+'{display:block}'
              for i in range(1,8)) + '''</style>
<h1>Four spoke ends on f69v</h1>
<p>Scan 126 · left wheel · <a href="#s28">28</a> · <a href="#s1">1</a> ·
<a href="#s2">2</a> · <a href="#s15">15</a></p>
<p>The left image keeps the neighbours in the original orientation. The right image turns the same photograph so the green rim is on the right. Hover a row or focus an ink number to see its box in both photographs. Boxes overlap. They locate the book’s assignments and do not decide where a stroke belongs.</p>
<p><a href="first-pass.md">Initial reading</a> · <a href="locations.tsv">Location comparison</a> ·
<a href="README.md">Findings</a> · ''' +
f'<a href="{linked(tif)}">Local TIFF</a> · <a href="{src["yale_original_url"]}">Yale original</a></p>']
records = []
for n, word, cx, cy, angle in targets:
    name = f'spoke-{n:02}.png'
    c = crops[name]
    x, y, w, h = [int(c[k]) for k in ('x0','y0','width','height')]
    # Lossless extracts. Browser handles rotation and zoom, keeping the pixels available.
    subprocess.run(['vips','crop',tif,HERE/name,*map(str,(x,y,w,h))],check=True)
    files.append(HERE/name)
    group = [m for m in marks if int(m['word'])==word]
    assert len(group)==len(obs[n])
    assert runs[word]['ink']==' '.join(str(m['id']) for m in group)
    signs = ''.join(m.get('formToken') or m['token'] for m in group)
    turn = f'translate(150 60) rotate({angle}) translate({x-cx} {y-cy})'
    overlays, entries = [], []
    for i,(m,(initial,note)) in enumerate(zip(group,obs[n]),1):
        ink = m['id']
        r = loc[ink]
        assert m['code']==r['code'] and m['panels']==[1] and m['token']==keys[r['code']]
        assert r['box']==' '.join(map(str,m['box']))
        assert not m['part'] and not m['aliases'] and not m['variant'] and not m['tentative']
        assert ink not in held and ink not in outside
        url = f'../../parallel/index.html#126/1/{ink}'
        records.append(dict(spoke=n,panel_folio='f69v',**r,initial=initial,comparison=note,book=url,
                            photograph=linked(tif),source=src['yale_original_url']))
        l,t,rr,b = m['box']
        assert x<=l<rr<=x+w and y<=t<b<=y+h
        overlays.append(f'<polygon class="p{i}" points="{l-x},{t-y} {rr-x},{t-y} {rr-x},{b-y} {l-x},{b-y}"/>')
        entries.append(f'<tr class="r{i}"><td><a href="{url}">{ink}</a></td><td>{r["code"]}</td>'
                       f'<td>{escape(initial)}</td><td>{escape(note)}</td></tr>')
    photo = f'<image href="{name}" width="{w}" height="{h}"/>'+''.join(overlays)
    parts.append(f'''<article id="s{n}"><h2>Spoke {n}</h2>
<div class="pictures">
<svg class="context" viewBox="0 0 {w} {h}"><title>Original orientation with neighbours</title>{photo}</svg>
<svg viewBox="0 0 300 120"><title>Turned detail</title><g transform="{turn}">{photo}</g></svg></div>
<p>Book run {word} &nbsp; <span class="sign">{escape(signs)}</span></p>
<div class="wide"><table><thead><tr><th>Ink</th><th>Book</th><th>Photo reading</th><th>Comparison</th>
</tr></thead><tbody>{''.join(entries)}</tbody></table></div></article>''')
parts.append('</html>')
(HERE/'index.html').write_text('\n'.join(parts))
with (HERE/'locations.tsv').open('w') as f:
    writer = csv.DictWriter(f, fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
files += [HERE/'locations.tsv', HERE/'index.html', HERE/'compare.py']
(HERE/'checksums.sha256').write_text(''.join(f'{digest(p)}  {linked(p)}\n' for p in files))
print(f'Validated {len(records)} positions, {len(targets)} runs.')
