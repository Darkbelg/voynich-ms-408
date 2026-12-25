"""Build the offline photographic index from the verified spacing records."""
from pathlib import Path
from html import escape
import csv
D=Path(__file__).resolve().parent
def read(p):
    with open(D/p) as f:return list(csv.DictReader(f,delimiter='\t'))
sources={int(Path(r['path']).name[:3]):r for r in read('../sources.tsv') if r['path'].endswith('.tif')}
items=[]
for row in read('spacing.tsv'):
    first,_,last=row['inks'].split()
    source=sources[int(first[:3])]
    stage='Earlier' if row['sample']=='fit' else 'Later'
    label='f'+row['folio']+' · line '+row['line']
    x,y,a,b=row['box'].split()
    notes=''
    if row['review']=='initial':
        notes='<p><a href="readers.md">Read both observations</a></p>'
    else:
        n=int(row['review'])
        for letter in 'ab':
            note=read('spacing/'+letter+str((n-1)//11+1)+'.tsv')[(n-1)%11]
            assert int(note['n'])==n
            notes+='<p><b>'+letter.upper()+'</b> '+escape(note['observations'])+'</p>'
    full='../'+source['path']
    assert (D/full).exists() and (D/row['photo']).exists()
    items.append(f"""<article id="i{first}" data-stage="{stage}" data-gap="{row['book_gap']}" data-difference="{row['minimum_difference']}">
<header><h2>{label}</h2><span>{stage}</span></header>
<a href="{row['photo']}"><img loading="lazy" src="{row['photo']}" alt="Writing around {first} on {label}. Follow the descending curl in the middle row."></a>
<p class="num">A &nbsp; {row['a_before']} → {row['a_after']} px &emsp; B &nbsp; {row['b_before']} → {row['b_after']} px</p>
<p>Book division &nbsp; <b>{row['book_gap']}</b></p>
<details><summary>Ink and reader notes</summary>
<p>{first}–{last[-3:]}<br>x{x}–{a} &nbsp; y{y}–{b}</p>{notes}
<p><a href="../../parallel/index.html?lines#{first[:3]}/0/{first}">Visual book</a> · <a href="{full}">Local TIFF</a> · <a href="{source['url']}">Yale</a></p>
</details></article>""")
assert len(items)==47
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Space around the curl · Beinecke MS 408</title>
<link rel="stylesheet" href="../../font/forms.css">
<style>
*{box-sizing:border-box}body{background:#f7f5ef;color:#242920;font:16px/1.48 system-ui;margin:0 auto;padding:24px;max-width:1370px}
a{color:#23554d;text-underline-offset:3px}h1{font:2.5rem Georgia;margin:.4em 0}h2{font:1.26rem Georgia;margin:0}
body>p{max-width:760px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(345px,100%),1fr));gap:18px;align-items:start}
article{background:#fffdf9;border:1px solid #d6d2c7;padding:15px}img{width:100%;display:block}
header,nav{display:flex;align-items:center;gap:12px;flex-wrap:wrap}header{justify-content:space-between;margin-bottom:12px}
header span,output{color:#45635c;font-size:.92em}nav{padding:10px 0 20px}article p{font-size:.92em;margin:8px 0}
summary{cursor:pointer;color:#23554d}select{font:inherit;border:1px solid #777c70;padding:5px;background:white;color:#23372c}
.num{font-variant-numeric:tabular-nums;font-weight:600}article:target{outline:2px solid #387568}
</style>
<body><a href="README.md">Study</a> · <a href="spacing.tsv">Measurements</a> · <a href="ink/112r.png">Repeated example on f112r</a>
<h1>Space around the curl</h1>
<p>Look at the middle row. Find the two lobes, the descending curl and the low pair under a bar. A and B give two readers’ estimates of the gap <b>before → after</b> the curl, in pixels on the original Yale photograph. Each site has two readings. Readers vary by batch.</p>
<p>These 47 examples were selected through the visual book. The division is the book’s assessment of the gap after the curl. A wide gap need not separate words. Open a photograph to see it at its original size.</p>
<nav><select aria-label="Sample" id="stage"><option value="">All entries</option><option>Earlier</option><option>Later</option></select>
<select aria-label="Book division" id="gap"><option value="">All divisions</option><option>possible</option><option>clear</option></select>
<select aria-label="Order" id="order"><option value="">Manuscript order</option><option value="difference">Smallest difference first</option></select>
<output id="count" aria-live="polite">47 photographs</output></nav>
<main>"""+'\n'.join(items)+"""</main>
<script>
const grid=document.querySelector('main'), cards=Array.from(grid.children);
const value=id=>document.getElementById(id).value;
function render(){
 let n=0;
 const sorted=cards.slice();
 if(value('order'))sorted.sort((a,b)=>a.dataset.difference-b.dataset.difference);
 for(const card of sorted){
   card.hidden=['stage','gap'].some(k=>value(k)&&value(k)!==card.dataset[k]);
   if(!card.hidden)n++;
   grid.append(card);
 }
 document.getElementById('count').textContent=n+' photographs';
}
document.querySelectorAll('select').forEach(el=>el.addEventListener('change',render));
render();
</script></body></html>"""
(D/'index.html').write_text(html+'\n')
