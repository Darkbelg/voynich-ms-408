"""Small offline comparison drawn directly from extremes.csv."""
from pathlib import Path
import csv
base=Path(__file__).resolve().parent
with (base/'extremes.csv').open() as f:
    data={(r['test'],r['source'],r['edge']):r for r in csv.DictReader(f)}
html=['''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Where recurring forms occur</title><style>
body{margin:0;color:var(--foreground,CanvasText);font:14px/1.35 var(--font-sans,system-ui)}
h2{font-size:16px;margin:0 0 4px}p{margin:0;color:var(--muted-foreground,GrayText);font-size:12px}
section{display:grid;grid-template-columns: minmax(94px,1fr) repeat(2,minmax(0,1.3fr));column-gap:5%;row-gap:12px;align-items:center;margin:15px 0}
label{font-weight:550;font-size:13px}.cell{font:12px/1.4 var(--font-mono,monospace);font-variant-numeric:tabular-nums}
.track{margin-top:4px;background:var(--secondary,#e2e4e6);border-radius:3px;height:7px;overflow:hidden}
.bar{height:7px;background:var(--chart-1,#267970)}.last .bar{background:var(--chart-2,#9b6036)}
@media(max-width:440px){section{column-gap:3%}label,.cell{font-size:11px}}
</style></head><body>
<h2>How often does a form stay at one end?</h2>
<p>For each end, the form most often confined there, among forms seen at least 20 times.</p>
<section><span></span><b>At the start</b><b>At the end</b>''']
for test,source,label in [('ZL_base','ZL','MS 408 · ZL'),('IT_base','IT','MS 408 · IT'),
                          ('ZL_base','Michael','Service record'),('fixed_B','other','Other passages')]:
    html.append('<label>'+label+'</label>')
    for edge in ('first','last'):
        r=data[test,source,edge]
        pct=100*int(r['at_edge'])/int(r['total'])
        html.append(f'''<div class="cell {edge}"><b>{r['unit']}</b> {r['at_edge']}/{r['total']}<div class="track"><div class="bar" style="width:{pct:.3f}%"></div></div></div>''')
html.append('''</section><p>Each bar runs from 0 to 100%. Counts use all held-out groups of 3–8 units. The two MS 408 editions cover the same leaves. Both comparison samples come from Michael of Rhodes, pp. 92b–93b and 125b, 135b, 192b. This is a retrospective check.</p></body></html>''')
(base/'comparison.html').write_text('\n'.join(html))
