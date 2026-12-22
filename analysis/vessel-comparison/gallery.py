import csv,html
from pathlib import Path
pairs={r['id']:r for r in csv.DictReader(open('../plant-label-index/index.csv'))}
notes=[
('203','Very likely repeated','Two round scalloped leaves carry pale hooked veins. Beneath them a dotted collar sits over a swelling and five branches, the inner ones with short spurs. The upper leaf tiers and fruit are missing from the red drawing. No clear separate inscription.'),
('206','Very likely repeated','A blue flared flower, a green star and an ochre shoulder above a pale fringe with a long leftward tail. The short version has fewer flowers and stars. The fold obscures connections. No clear separate inscription.'),
('212','Very likely repeated','Off-centre crown, oblique gaps, a change from straight to hooked projections and a long tip returning underneath. A short inscription is visible.'),
('213','Plausible companion to 212','Round cut ends, sideways sections and thin dangling rootlets. The number of visible stems and segments differs. Its position beside 212 strengthens this case.'),
('94','Probable related drawing','Notched arrowhead leaves on a bending stem followed by hanging clusters of red dots. The larger drawing has two sprays and a very different root. Drawing 94 itself shows much of a plant.'),
('117','Plausible','Pairs of narrow toothed triangles with blunt bases on curved stalks. Three and four tiers. The comparison concerns the leaves.'),
('80','Plausible','Two red straps enclose a small opening and cross once. Their ends turn in different directions.'),
('113','Plausible','A hatched rim and two crossing bands. The larger drawing adds finer strands and several stems. The separate comparison with nearby prose is especially useful here.'),
('240','Plausible','A flared collar, narrow neck, lateral strands and a central crossing. The top and outer branches differ.'),
('205','Weaker','A light crown with short points and sweeping outside roots. The number of main branches differs.')]
out=['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MS 408 · Plant comparisons</title>
<style>body{margin:30px auto;width:min(93%,900px);color:#293a31;background:#faf7ed;font:17px/1.5 system-ui}h1,h2{font:normal 2em Georgia}h2{font-size:1.55em}a{color:#116356}section{border-top:1px solid #c7ccba;margin-top:30px}article{display:grid;grid-template-columns:1fr 1fr;gap:14px}img{width:100%;height:clamp(170px,41vw,370px);object-fit:contain;display:block;margin:10px 0}small{display:block;color:#546459;font-size:13px}nav a{margin-right:12px;line-height:2}div{min-width:0}p{max-width:78ch}</style>
<h1>Which plants appear twice?</h1><p>Ten comparisons selected from 238 pairs. The evidence concerns recurring drawings. Botanical names and the meaning of the writing remain open. Click a drawing for a larger view.</p>
<nav><a href="README.md">Findings</a> <a href="readers.md">Reader notes</a> <a href="../plant-label-index/index.html">All 238</a></nav><nav>'''+''.join('<a href="#'+i+'">#'+i+'</a>' for i,_,_ in notes)+'</nav>']
for n,grade,note in notes:
 r=pairs[n]
 out.append(f'<section id="{n}"><h2>#{n} · {grade}</h2><article>')
 for key,kind in [('source','plant'),('target','detail')]:
  path=f'../plant-label-index/views/{n}-{kind}.jpg'
  box=r['source_box' if key=='source' else 'target_part_box']
  special={('203','target'):('203-wide','1250,1860,2830,3710'),('206','source'):('206-wide','5100,60,8130,1490'),('206','target'):('064','full page'),('94','target'):('174','full page')}
  if (n,key) in special:
   name,box=special[n,key];path=f'views/{name}.jpg'
  out.append(f"""<div><b>{r[key+'_folio']} · scan {r[key+'_scan']}</b><a href="{path}"><img src="{path}" alt="{kind} of {n}"></a><a href="{r[key+'_file']}">Local scan</a> · <a href="{r[key+'_url']}">Yale</a><small>{box}</small></div>""")
 out.append(f'</article><p>{html.escape(note)}</p><a href="../plant-label-index/index.html#{n}">Inspect the writing for #{n}</a></section>')
Path('gallery.html').write_text(''.join(out))
