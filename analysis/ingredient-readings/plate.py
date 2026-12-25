"""Generate a local photo comparison from intact Yale colour windows."""
from pathlib import Path
import csv,subprocess
h=Path(__file__).resolve().parent
def read(p):
    with p.open() as f: yield from csv.DictReader(f,delimiter='\t')
cases=list(read(h/'5/sites.tsv'))
numbers={s['ink']:s for s in read(h/'5/counts.tsv')}
locs={int(s['ink']):s for s in read(h.parent/'dictionary/10-review/visual/symbols/current/locations.tsv') if s['ink'] in set(numbers)|{'196017011','196042028','172013011'}}
files={Path(s['path']).name[:3]:s for s in read(h/'sources.tsv') if '/images/' in s['path']}
output=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Counting the short strokes · Beinecke MS 408</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#28261f;background:#f7f4ed;font:17px/1.53 Georgia,serif}
main{width:min(1040px,94%);margin:38px auto 80px}h1{font-size:clamp(32px,5vw,54px);line-height:1.04;font-weight:500;letter-spacing:-.03em;margin:16px 0}
h2{font-size:25px;font-weight:500;margin:32px 0 10px}p{max-width:76ch}a{color:#235e53;text-underline-offset:3px}
nav,small,summary,label,.small{font:14px/1.45 system-ui,sans-serif}
nav{display:flex;justify-content:space-between;border-bottom:1px solid #b2b1a3;padding:10px 0;color:#555640}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr));gap:16px}
figure{margin:0;min-width:0;background:#fffdf9;border:1px solid #d5cfbf}img{display:block;width:100%;height:auto}
figcaption{padding:10px 14px}small{display:block;color:#57564c}summary,label{cursor:pointer;color:#175e53}summary{margin-top:8px}details img{margin:9px 0}
b{font-weight:600;color:#174e45}section{border-bottom:1px solid #d7cebe;padding:2px 0 22px}
#hide:checked~section .result{display:none}label{padding:12px 0 12px 3px}input{accent-color:#175e53}footer{margin-top:24px}
@media print{figure{break-inside:avoid}nav,label,input,summary{display:none}}
</style>
<main><nav><span>BEINECKE MS 408 &nbsp; / &nbsp; COLOUR PHOTOGRAPHS</span><a href="README.md">Research record</a></nav>
<h1>Count up to the bowl</h1>
<p>Find the low curve after the tall pair. Count the short downward strokes that follow it, including any leg attached to that curve. Stop before the heavy left side of the final bowl. Whether the first stroke joins the curve is a separate question.</p>
<input type="checkbox" id="hide"><label for="hide">Hide the counts and predictions for a first look</label>
<section><h2>The three original passages</h2><div class="grid">''']
def panel(n,folio,context,title,count,note):
    m=locs[n]; x,y,X,Y=map(int,m['box'].split())
    left=(x+X)//2-96
    top=(y+Y)//2-46
    p=files[str(m['scan']).zfill(3)]
    photo=h/('details/'+str(n)+'.png')
    photo.parent.mkdir(exist_ok=True)
    subprocess.run(['vips','crop',h/p['path'],photo,str(left),str(top),'180','92'],check=True)
    output.append(f'''<figure><img src="details/{n}.png" width="180" height="92" alt="{folio}, ink {n} enlarged"><figcaption>
    <strong>{folio}</strong> · {n}<small>Window from x{left}, y{top} · 180 × 92 px</small>
    <div class="result"><b>{count} short strokes</b> {title}<small>{note}</small></div>
    <details><summary>Surrounding lines</summary><a href="{context}"><img alt="Wider detail on {folio}" src="{context}"></a>
    <small><a href="{p['path']}">Full local scan</a> · <a href="{p['url']}">Yale original</a></small></details></figcaption></figure>''')
for n,folio,p,count,note in [(196017011,'f111v · 17','r17',3,'Leg and two others.'),(196042028,'f111v · 42','r42',2,'The link to the first is faint or absent.'),(172013011,'f95v1 · 13','r13',3,'A thin stroke descends from the line above.')]:
    panel(n,folio,'4/'+p+'.png','',count,note)
output.append('''</div></section><section><h2>The test across four sheets</h2><p class="result">On the left, the following group resembles the one on f111v line 42. On the right, a nearby example has a different follower. The predicted count was two on the left and three on the right. Only f76r gives that contrast. Its partner f83v does not.</p><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(405px,100%),1fr))">''')
for s in sorted(cases,key=lambda s:(int(s['scan']),-int(s['same_follower']))):
    n=s['disputed'];r=numbers[n]
    panel(int(n),s['folio'],'5/'+n+'.png','· expected '+s['prediction'],r['a'],r['qualification'])
output.append('''</div></section><footer class="small"><a href="5/README.md">Scoring and exceptions</a> · <a href="5/sites.tsv">Ink coordinates</a> · <a href="sources.tsv">Originals and checksums</a><p>Each close view uses the same dimensions in the ordinary Yale scan. Open the surrounding lines to see the next expression and the intervening space.</p></footer></main></html>''')
(h/'index.html').write_text('\n'.join(output))
