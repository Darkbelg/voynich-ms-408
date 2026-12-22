"""Publish the eight photographed comparisons in book type."""
from pathlib import Path
import csv, html, json, re
here=Path(__file__).resolve().parent
def read(name):
    with open(here/name) as f:return list(csv.DictReader(f,delimiter='\t'))
rows=read('register.tsv')
keys={r['code']:r['symbol'] for r in read('../../parallel/groups.tsv')}
variants=json.loads((here/'../../parallel/book.js').read_text().strip().removeprefix('const book=').rstrip(';'))['variants']
keys.update({k:v['symbol'] for k,v in variants.items() if 'symbol' in v})
chunks=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eight spokes · f69v</title><link rel="stylesheet" href="../../font/forms.css">
<style>
body{max-width:970px;background:#faf9f4;color:#292d31;font:16px/1.5 system-ui;margin:auto;padding:1.5rem}
a{color:#155a69}nav a{margin-right:1rem}h1,h2{font:2rem Georgia,serif}h2{font-size:1.45rem;border-top:1px solid #aa9784;padding-top:1rem;margin:2.4rem 0 1rem}
img{max-width:100%;height:auto}.forms{font:400 50px/1.6 "MS 408 Forms";text-rendering:geometricPrecision;white-space:nowrap;display:block}
small{font-size:14px;display:block}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:1rem}
details{margin:.5rem 0}summary{cursor:pointer}h3{margin:0;font:600 16px system-ui}
table{border-collapse:collapse;font-size:13px;width:100%}td,th{text-align:left;padding:.32rem;border-bottom:1px solid #ccc}
</style><body><h1>Eight radial labels on f69v</h1>
<p>Turn the outer edge to the left and the green tip to the right. The first reading shows proposed tall tips. The current book leaves these tips unspecified. Each label is a single run in the book. Readings are provisional.</p>
<nav><a href="../../../images/126_69v_and_70r_1006199.tif">Yale TIFF</a><a href="https://collections.library.yale.edu/download/tiff/1006199">Original</a><a href="left.jpg">Panel</a><a href="register.tsv">Ink register</a>''']
for obs in read('initial.tsv'):
    i=obs['number']
    chunks.append(f'<a href="#s{i}">{i}</a>')
chunks.append('</nav>')
for obs,note in zip(read('initial.tsv'),read('notes.tsv'),strict=True):
    label=obs['number']
    assert label==note['number']
    parts=[r for r in rows if r['label']==label]
    m=parts[0]
    x,y,b,d=zip(*(map(int,r['box'].split()) for r in parts))
    current=''.join(keys[r['code']] for r in parts)
    first=''.join(keys[r] for r in obs['outer_to_inner'].split())
    gap=round((int(note['left_end'])-int(note['left_start']))/3)
    table=''.join(f"""<tr><td><a href="{r['book']}">{r['ink']}</a></td><td>{r['code']}</td><td>{r['box']}</td><td>{r['near_centre_x']}, {r['near_centre_y']}</td></tr>""" for r in parts)
    chunks.append(f'''<section id="s{label}"><h2>Label {label} · row {m['row']}</h2>
    <div class="cols"><div><h3>Independent first reading</h3><span class="forms">{first}</span><small>{obs['outer_to_inner']}</small></div>
    <div><h3>Current book</h3><span class="forms">{current}</span><small>{' '.join(r['code'] for r in parts)}</small></div></div>
    <p><a href="{m['line_link']}">Ink {m['ink']}–{parts[-1]['ink']}</a> · x{min(x)}–{max(b)}, y{min(y)}–{max(d)} · <a href="{m['book']}">Visual book</a></p>
    <img src="{label}-near.png" alt="Turned photograph of label {label}, enlarged threefold">
    <details><summary>See nearby spokes, unturned photograph and nearest-pixel enlargement</summary>
    <img src="{label}-context.png" alt="Nearby spokes"><img src="{label}-around.png" alt="Unturned photograph">
    <img src="{label}-detail.png" alt="Fourfold enlargement of the low bodies and ending"></details>
    <details><summary>Book boxes and centres</summary><table><tr><th>Ink</th><th>Group</th><th>TIFF left top right bottom</th><th>Centre in 3× view</th></tr>{table}</table></details>
    <p><b>Before comparison</b> {html.escape(' '.join(obs[k] for k in ('outer_and_tall','after_tall','ending','footnote')))}</p>
    <p><b>After comparison</b> {html.escape(note['comment'])} Gap before the ending estimated at {gap} original pixels. Positions given in this paragraph refer to the 3× image at its native size.</p></section>''')
chunks.append('</body></html>')
page=''.join(chunks)
for link in re.findall(r'(?:src|href)="([^"]+)"',page):
    if not link.startswith(('https:','#')):assert (here/link.split('#')[0]).is_file(),link
(here/'index.html').write_text(page)
