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
<title>Eight spokes · f67v</title><link rel="stylesheet" href="../../font/forms.css">
<style>
body{max-width:970px;background:#faf9f4;color:#292d31;font:16px/1.5 system-ui;margin:auto;padding:1.5rem}
a{color:#155a69}nav a{margin-right:1rem}h1,h2{font:2rem Georgia,serif}h2{font-size:1.45rem;border-top:1px solid #aa9784;padding-top:1rem;margin:2.4rem 0 1rem}
img{max-width:100%;height:auto}.forms{font:400 50px/1.6 "MS 408 Forms";text-rendering:geometricPrecision;white-space:nowrap;display:block}
small{font-size:14px;display:block}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:1rem}
details{margin:.5rem 0}summary{cursor:pointer}h3{margin:0;font:600 16px system-ui}
</style><body><h1>Eight spokes on f67v</h1>
<p>Read from the face outward. Each detail shows more of the spoke than the six forms being compared. Spaces in the book column are trial cuts. The first reading preserves impressions of the tall tips before checking the inventory. See the observations for other possible divisions.</p>
<nav><a href="../../../images/122_67v_1006195.tif">Yale TIFF</a><a href="https://collections.library.yale.edu/download/tiff/1006195">Original</a><a href="register.tsv">Ink register</a>''']
for obs in read('initial.tsv'):
    ray=obs['ray']
    chunks.append(f'<a href="#s{ray}">{ray}</a>')
chunks.append('</nav>')
for obs in read('initial.tsv'):
    ray=obs['ray']
    parts=[r for r in rows if r['ray']==ray and int(r['position'])<=6]
    assert len(parts)==6
    m=parts[0]
    x,y,b,d=zip(*(map(int,r['box'].split()) for r in parts))
    current=''.join(keys[r['code']]+(' ' if r['trial_after']=='space' else '') for r in parts)
    first=''.join(keys[r['initial']] for r in parts)
    title='Eastern spoke' if ray=='east' else ray+'° clockwise from noon'
    chunks.append(f'''<section id="s{ray}"><h2>{title} · row {m['row']}</h2>
    <div class="cols"><div><h3>Independent first reading</h3><span class="forms">{first}</span><small>{obs['first_six']}</small></div>
    <div><h3>Current book</h3><span class="forms">{current}</span><small>{' '.join(r['code'] for r in parts)}</small></div></div>
    <p><a href="{m['line_link']}">Ink {m['ink']}–{parts[-1]['ink']}</a> · x{min(x)}–{max(b)}, y{min(y)}–{max(d)} · <a href="{m['book']}">Visual book</a></p>
    <img src="{ray}-near.png" alt="Opening of the spoke, upright">
    <details><summary>See nearby rays and the full line</summary><img src="{ray}-context.png" alt="Wider view of this spoke"></details>
    <p>{html.escape(obs['observation'])} {html.escape(obs['uncertainty'])}</p>
    <p>Approximate gaps, in original pixels. {html.escape(obs['gaps_in_original_px'])}</p></section>''')
chunks.append('</body></html>')
page=''.join(chunks)
for link in re.findall(r'(?:src|href)="([^"]+)"',page):
    if not link.startswith(('https:','#')):assert (here/link.split('#')[0]).is_file(),link
(here/'index.html').write_text(page)
