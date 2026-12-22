"""Generate an offline finding aid without altering the acquired documents."""
from pathlib import Path
import csv,html,json,re,os
from html import escape as esc

os.chdir(Path(__file__).resolve().parent)
source={i["path"]:i["url"] for i in csv.DictReader(open("sources.tsv"),delimiter="\t")}
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Herbals, medical recipes and the zodiac · Northern Italy</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:1.6rem min(4vw,48px) 5rem;background:#fffdf6;color:#202b27;font:17px/1.45 system-ui,sans-serif;max-width:1450px}
header>p:first-child{color:#7a311c;text-transform:uppercase;letter-spacing:.08em;font-size:.81rem;font-weight:bold}
h1,h2{font:normal clamp(1.9rem,4vw,3rem)/1.07 Georgia,serif;margin:1rem 0}h2{font-size:clamp(1.55rem,3vw,2.1rem)}p{max-width:78ch;margin:.7rem 0}
a{color:#145c58;text-underline-offset:.16em}a:hover{color:#993808}
nav{display:flex;align-items:center;gap:.45rem 1rem;flex-wrap:wrap;font-size:.95rem;background:#fffdf6;padding:.65rem 0;border-block:1px solid #d5cfbf;margin:1.1rem 0}
section{margin:2rem 0 3rem}input{font-size:1rem;width:min(16rem,100%);border:1px solid #817560;padding:.5rem;background:white}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,215px),1fr));gap:1.8rem 1rem;margin:1rem 0}
figure{margin:0;min-width:0}figure:target{outline:2px solid #b65b29;outline-offset:6px}img{display:block;width:100%;height:265px;object-fit:contain;background:#f0ede4}
figcaption{font-size:.87rem;margin-top:.35rem}b{color:#65311b}small{font-size:.8rem}output{color:#555}
details{margin-top:1.5rem}summary{cursor:pointer;color:#145c58}dl{max-width:90ch}dt{font-weight:bold;margin-top:1rem}dd{margin:0}
@media(min-width:850px){nav{position:sticky;top:0;z-index:1}*{scroll-margin:95px}}
</style>
<header><p>Manuscripts in American collections · Northern Italy</p>
<h1>Herbals, recipes and the zodiac</h1>
<p>Choose a photograph to open its local file. “Record” opens an archived catalogue entry. Links marked ↗ go to the holding library. Search includes the Morgan’s descriptions and our selected Yale captions. Try <i>aloe</i>, <i>Aquarius</i> or <i>9v</i>.</p></header>
<nav><a href="#paneth">Yale 28</a><a href="#m355">Morgan M.355</a><a href="#m873">Morgan M.873</a><a href="findings.md">Notes</a><a href="sources.tsv">Sources</a>
<input type="search" aria-label="Search folios and catalogue descriptions" id="query" placeholder="Search pages"><output id="count" aria-live="polite"></output></nav>''']
pan=Path('originals/paneth')
pdf=pan/'volume.pdf'
ms=json.loads((pan/'manifest.json').read_text())
out.append(f'''<section id="paneth"><h2>Yale Medical MS 28 · Paneth codex</h2>
<p>Bologna, 1300–1325 according to Yale. The numbers below are PDF pages. Compare <a href="#p684">the powder recipes</a> with <a href="#p1215">the list before the aloe entry</a>. A water carrier appears at the start of a work on water and air.</p>
<p><a href="{pdf}">Complete PDF · 587 MB</a> &nbsp; <a href="{source[str(pdf)]}">Yale PDF ↗</a> &nbsp; <a href="https://collections.library.yale.edu/catalog/16960307">Catalogue ↗</a></p><div class="grid">''')
for page,cap in [(174,'Water carrier · catalogued as Aquarius'),(684,'Electuary and powders · ligni aloes'),(685,'Recipes continued'),(686,'Recipes continued'),(687,'Recipes continued'),(688,'End of the recipe collection'),(698,'Tacuinum sanitatis'),(1182,'Macer on herbs · Artemisia'),(1214,'Liber herbolarii · Circa instans'),(1215,'De aloe · list and entry')]:
 img=pan/f'scans/{page-1:04d}.jpg'
 out.append(f'<figure id="p{page}"><a href="{img}"><img loading="lazy" src="{img}" alt="{cap}"></a><figcaption><b>PDF {page}</b> · {cap}<br><a href="{pdf}#page={page}">In context</a> · <a href="{source[str(img)]}">Yale ↗</a></figcaption></figure>')
out.append('</div><details><summary>Yale catalogue metadata from the saved IIIF manifest</summary><dl>')
for row in ms['metadata']:
 out.append('<dt>'+esc(row['label']['en'][0])+'</dt><dd>'+'<br>'.join(esc(v) for v in row['value']['none'])+'</dd>')
out.append('</dl></details></section>')
for code,title,note in [('m355','Morgan M.355 · Calendar for Ravenna','Milan, 1386. Zodiac signs run from Aquarius to Capricorn in calendar order. Compare the feast dial on <a href="#m355-9r">9r</a> with the body on <a href="#m355-9v">9v</a>.'),
 ('m873','Morgan M.873 · Compendium Salernitanum','Italy, possibly Venice, 1350–1375. Begin with <a href="#m873-1r">1r</a> and compare the short labels on <a href="#m873-81v">81v</a>.')]:
 folder=Path('originals',code)
 out.append(f'<section id="{code}"><h2>{title}</h2><p>{note} <a href="{source[str(folder/"index.html")]}">Morgan gallery ↗</a></p><div class="grid">')
 for rec in sorted(folder.glob('[0-9][0-9][0-9].html')):
  text=rec.read_text(errors='replace')
  fol=re.search(r'ZOOMTITLE.*?fol\. (\d+[rv])"',text)[1]
  image=folder/re.search(r'ZOOMIMAGE.*?/([^/]+\.jpg)"',text)[1]
  assert image.is_file()
  desc=re.search('<p style="width: 400px;">(.*?)</p>',text,re.S)
  desc=html.unescape(re.sub('<[^>]*>',' ',desc[1] if desc else ''))
  words=' '.join(sorted(set(re.findall(r"[\w]+",desc.casefold()))))
  label=''
  if code=='m355':
   label=' · '+{1:'Instructions',14:'Feast dial',15:'Zodiac Man'}.get(int(rec.stem),desc.split(' --')[0].replace('Zodiac Sign: ',''))
  details=''.join(f' · <a href="{d}">Detail {i}</a>' for i,d in enumerate(sorted(folder.glob(image.stem+'?.jpg')),1))
  out.append(f'<figure id="{code}-{fol}" data-terms="{esc(words)}"><a href="{image}"><img loading="lazy" src="{image}" alt="{code} folio {fol}"></a><figcaption><b>f. {fol}</b>{esc(label)}{details}<br><a href="{rec}">Record</a> · <a href="{source[str(rec)]}">Morgan ↗</a></figcaption></figure>')
 out.append('</div></section>')
out.append('''<footer>Photographs and catalogue records from Yale University Library and The Morgan Library &amp; Museum. The archived catalogue HTML retains external styling and image links. All photographs on this page load from local files.</footer>
<script>
const query=document.getElementById('query'), count=document.getElementById('count');
function filter(){
 const q=query.value.toLowerCase().trim().split(/\\s+/);let hits=0;
 for(const sec of document.querySelectorAll('section')){
   let visible=0;
   for(const f of sec.querySelectorAll('figure')){
     const s=[f.id,f.textContent,f.dataset.terms||''].join(' ').toLowerCase();
     f.hidden=!q.every(t=>s.includes(t)); if(!f.hidden)visible++;
   }
   sec.hidden=!visible;hits+=visible;
 }
 count.textContent=hits+' '+(hits===1?'page':'pages');
}
query.addEventListener('input',filter);
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{query.value='';filter()}));
filter();
</script></html>''')
Path('index.html').write_text('\n'.join(out))
