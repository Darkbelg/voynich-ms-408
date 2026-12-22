"""Small offline comparison to audit orientation and radial counts."""
import html,math
from evidence import D,table,coords,audit,A
audit()
ink=list(table(D/'ink.tsv'))
arches=list(table(D/'arches.tsv'))
tips=list(table(D/'tips.tsv'))
marks=list(table(D/'traces.tsv'))
key={r['code']:r['symbol'] for r in table(A/'parallel/groups.tsv')}
key.update({'G7a':key['G7'],'':'?'})
intro="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Six inner inscriptions · f70r1</title><link rel="stylesheet" href="../../font/forms.css">
<style>
body{background:#faf7ef;color:#302b29;font:18px/1.46 Georgia,serif;max-width:60rem;margin:2.5rem auto;padding:0 1rem}
h1,h2{line-height:1.13}h1{margin-bottom:.75rem}h2{margin-top:2rem}p{max-width:76ch}
img,svg{max-width:100%;height:auto}button,a{color:#12535c}button{font:inherit;border:1px solid #12535c;padding:.38em .7em;border-radius:.2em;background:#faf7ef;cursor:pointer;margin:.2rem .25rem .25rem 0}
button[aria-pressed=true]{color:white;background:#12535c}.plate{position:relative;max-width:50rem}.plate img{display:block;width:100%}.plate svg{position:absolute;inset:0;width:100%;pointer-events:none}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(23rem,100%),1fr));gap:1.2rem}article{border-top:1px solid #bba78f;margin-top:1.2rem;padding-top:.7rem}article img{display:block;width:100%}
h3{margin:.5rem 0}article p{margin:.6rem 0}.signs{font:50px/1.3 "MS 408 Forms"}.key,.meta,nav,button,table{font:15px/1.55 system-ui,sans-serif}
.key,.meta{color:#645744}table{border-collapse:collapse;width:100%}td,th{padding:.5rem .3rem;border-bottom:1px solid #d5c6b6;text-align:left}nav a{margin-right:1rem}
svg text{font:bold 12px system-ui;fill:#013f50;stroke:#fffdf9;paint-order:stroke;stroke-width:3;text-anchor:middle;dominant-baseline:middle}.off{display:none}
</style><main><nav><a href="context.png">Whole wheel</a><a href="#groups">Six readings</a><a href="#counts">Check the count</a><a href="ink.tsv">Ink positions</a></nav>
<h1>Six inner inscriptions on f70r1</h1>
<p>Scan 126 · Follow the writing from the arches toward the centre. Northwest is a convenient place to begin comparing sectors. It has no evident priority in the drawing.</p>
<div id="buttons"><button data-id="numbers" aria-pressed="true">Arch numbers</button><button data-id="dots" aria-pressed="false">Possible dashes</button><button data-id="rays" aria-pressed="false">Ray directions</button><button data-id="groupsbox" aria-pressed="false">Inscription boxes</button></div>
<div class="plate"><img src="centre.png" alt="The six-pointed ochre figure in its ring of arches"><svg viewBox="0 0 1020 1020">"""
def point(x,y):return int(x)-3557,int(y)-1213
def nlabel(x,y,n):return f'<text x="{x}" y="{y}">{n}</text>'
buf=[intro,'<g id="numbers">']
for a in arches:
    degree=(float(a['start_deg'])+float(a['end_deg']))/2
    x,y=point(*coords(degree,318 if 120<degree<300 else 307))
    buf.append(nlabel(x,y,a['arch']))
buf.append('</g><g id="dots" class="off" fill="none" stroke="#0063a5" stroke-width="1.5">')
for m in marks:
    x,y=point(m['x'],m['y'])
    buf.append(f'<circle cx="{x}" cy="{y}" r="6"/>')
buf.append('</g><g id="rays" class="off">')
for tip in tips:
    x,y=point(*coords(float(tip['deg']),320))
    a,b=point(tip['x'],tip['y'])
    buf.append(f'<path d="M510,510 L{x},{y}" fill="none" stroke="#9e3029" stroke-width="1.8" stroke-dasharray="6 4"/><circle cx="{a}" cy="{b}" r="6" fill="none" stroke="#9e3029" stroke-width="2"/>')
buf.append('</g><g id="groupsbox" class="off">')
names=['Northwest','Northeast','East','South','Southwest','West']
notes=['The pointed left end and the closed right loop sit above two shafts. A shallow curved stroke intervenes before the second oval. This reading was partly familiar from an earlier search.',
       'Two high returns are possible. A light centre on the left is less distinct than the right loop. No separate shallow turn before the next oval. The final descent is shorter.',
       'Only one long shaft reaches body level. Two similar pairs of a ring and a crossed eye with a fine diagonal follow. The first pocket has a faint tail.',
       'The book gives one arch at 126128004. In the photograph two short strokes are visible but I cannot decide whether a fine top joins them.',
       'The book gives two cups and a double lobe after the shafts. The penultimate form looks like a high hook to me. The last body has no clear waist and remains open.',
       'A descending pocket, two shafts, one shallow turn and an arch ending with a short leg. The final eye has a diagonal tail. A free upper left tip is possible.']
groups=[]
for i in range(6):
    g=[r for r in ink if int(r['sector'])==i+1];groups.append(g)
    x,y,u,v=map(int,g[0]['word_box'].split())
    l,t=point(x,y)
    buf.append(f'<rect x="{l}" y="{t}" width="{u-x}" height="{v-y}" stroke="#135963" stroke-width="2" fill="none"/>'+nlabel(l+9,t+11,i+1))
buf.append("""</g></svg></div>
<p class="meta">Controls add inspection guides over the unaltered image. The dashed lines project estimated ray tips from x4067 y1723. Toggle the overlays off to inspect the ink. <a href="pixels.png">Enlarge native pixels</a> · <a href="../../../images/126_69v_and_70r_1006199.tif">Local original</a> · <a href="https://collections.library.yale.edu/download/tiff/1006199">Yale</a></p>
<h2 id="groups">The six readings</h2><p>The images are rotated for comparison. The type and group numbers follow the current book. The comments record my visual judgment and disagreements.</p><div class="grid">""")
for i,g in enumerate(groups):
    first,last=g[0]['ink'],g[-1]['ink']
    seq=[r['variant'] or r['group'] for r in g]
    buf.append(f"""<article id="i{first}"><h3>{i+1} · {names[i]}</h3>
    <a href="sector{i+1}.png"><img loading="lazy" src="sector{i+1}.png" alt="{names[i]} inscription rotated inward"></a>
    <p class="signs">{''.join(key[c] for c in seq)}</p>
    <p class="key">{' '.join(c or '?' for c in seq)}</p>
    <p>{notes[i]}</p><p class="meta">Ink <a href="../../reading-book/index.html#126/{first}/0">{first}–{last}</a> · <a href="../../parallel/index.html#126/0/{first}">Visual book</a><br>Box {g[0]['word_box']}</p></article>""")
buf.append("""</div><h2 id="counts">Does each sign have two marks?</h2>
<p>The totals suggest this question after the fact. Test it where it can fail, in the individual sectors. Positions are editorial. Counts near ray tips can change if the division shifts.</p>
<table><thead><tr><th>Sector</th><th>Book positions</th><th>Twice that</th><th>Visible traces, estimated</th></tr></thead><tbody>""")
for i,g in enumerate(groups):
    count=sum(int(m['sector'])==i+1 for m in marks)
    buf.append(f'<tr><td>{names[i]}</td><td>{len(g)}</td><td>{2*len(g)}</td><td>{count}</td></tr>')
buf.append("""</tbody></table><p>All 29 marked arches are shown below in clockwise order, starting at arch 2. Read across the rows. <a href="blanks.png">Compare the other 29</a>.</p><img src="trace-review.png" alt="Patches centred on each marked arch, six per row">
<p><a href="arches.tsv">Arch boundaries</a> · <a href="traces.tsv">Marked positions</a> · <a href="tips.tsv">Ray tips</a> · <a href="source.tsv">Source</a></p>
<script>for(const b of document.querySelectorAll('button'))b.onclick=()=>b.setAttribute('aria-pressed',String(!document.getElementById(b.dataset.id).classList.toggle('off')))</script></main></html>""")
(D/'index.html').write_text(''.join(buf))
