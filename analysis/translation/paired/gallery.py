"""Small comparison sheet. The book's colour plates supply the original coordinates."""
from pathlib import Path
import csv, html, re
here=Path(__file__).resolve().parent
def table(path):
    with open(here/path) as f:return list(csv.DictReader(f,delimiter='\t'))
key={r['code']:r['symbol'] for r in table('../../parallel/groups.tsv')}
key['G7a']=key['G7']
pages=table('candidate.tsv')
z=[r for r in table('probes.tsv') if r['mode']=='whole-precise']
sheets=[
    ('plant','The three proposed parallels','The first two copies lie within lines. The third begins a line on a page with two plants.',[r for r in pages if r['scan'] in ['50','86']]),
    ('other','Other complete runs','Both the source runs and the reading book put divisions around these four positions or reach a row edge.',[r for r in pages if r['scan'] not in ['50','86'] and r['indexed']=='1']),
    ('inside','Other strings','These matches require looking inside a longer run or across a proposed division.',[r for r in pages if r['indexed']=='0']),
    ('caption','Between a tuber and a toothed blade','Compare the detached caption under the star on the Cancer page. Both end pockets descend. The tooth-like edge crowds the right pocket on f102v1.',[r for r in z if r['test']=='F237-right']),
    ('crossing','The nine positions across three runs','Only the middle run is complete. Compare the crossing with two additional cups before the descending pocket. The parallel includes a third block on f102v2.',[r for r in z if r['test']=='long2'])]
head='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Two historical pairs · MS 408</title><link rel="stylesheet" href="../../font/forms.css">
<style>
body{max-width:1120px;padding:1.6rem;margin:auto;background:#f9f7f0;color:#28261e;font:16px/1.5 system-ui}
a{color:#145857}h1,h2{font-family:Georgia,serif;font-weight:500;line-height:1.2;margin-bottom:.3em}
h2{font-size:1.65rem;margin-top:1.8em}.rows{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:18px}
article{padding:10px;background:white;border-top:1px solid #968e79;overflow-wrap:anywhere;font-size:14px}
.plate{position:relative;overflow:hidden;display:block;margin:.5em 0}
img{position:absolute;height:auto;max-width:none}.mark{position:absolute;box-shadow:0 0 0 1px #007777,0 0 0 1200px rgb(68 43 23 / 18%)}
.plate:hover .mark,.plate:focus .mark{display:none}.forms{font:400 42px/1.5 'MS 408 Forms';text-rendering:geometricPrecision}
small{font-size:13px;font-variant-numeric:tabular-nums}nav a{margin-right:1em}
</style><body><h1>Two historical pairs in MS 408</h1>
<p>Choose a photograph to inspect the writing in its full line. Hover or focus to hide the outline. Numbers locate the ink in the ordinary Yale scan.</p><nav>'''
chunks=[head]+[f'<a href="#{i}">{t}</a>' for i,t,_,_ in sheets]+['</nav>']
with open(here/'../../../index.csv') as f: sources={r['order']:r for r in csv.DictReader(f)}
for i,title,desc,subset in sheets:
    pat=subset[0]['forms']
    assert all(r['forms']==pat for r in subset)
    chunks.append(f'<section id="{i}"><h2>{title}</h2><div class="forms">{"".join(key[c] for c in pat.split())}</div><small>{pat}</small><p>{desc}</p><div class="rows">')
    for r in subset:
        s=r['scan']
        src=sources[s]
        l,t,x,y=map(int,r['box'].split())
        a,b=l-78,t-64
        w,h=x-l+156,y-t+128
        plate=f'../../parallel/plates/{int(s):03}.jpg'
        label=html.escape(f'Scan {s} · {r["folio"]} · row {r["row"]}')
        inks=r['ink'].split()
        chunks.append(f'''<article id="ink{inks[0]}"><b>{label}</b>
<a class="plate" style="aspect-ratio:{w}/{h}" href="{r['book']}"><img loading="lazy" alt="{label}" src="{plate}" style="width:{100*int(src['width'])/w:.5f}%;left:{-100*a/w:.5f}%;top:{-100*b/h:.5f}%">
<span class="mark" style="inset:{6400/h:.5f}% {7800/w:.5f}%"></span></a>
<small>Ink {inks[0]}–{inks[-1]}<br>x{l}–{x} · y{t}–{y}</small><br>
<a href="{r['local']}">TIFF</a> · <a href="{r['yale']}">Yale</a> · <a href="../../parallel/index.html#{s}/0/{inks[0]}">Visual book</a> · <a href="{r['book']}">Reading book</a></article>''')
    chunks.append('</div></section>')
chunks.append('</body></html>')
page=''.join(chunks)
for link in re.findall(r'(?:src|href)="([^"]+)"',page):
    if not link.startswith(('https:','#')):assert (here/link.split('#')[0]).is_file(),link
(here/'index.html').write_text(page)
