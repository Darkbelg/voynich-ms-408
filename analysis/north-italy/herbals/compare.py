"""Build the offline comparison entirely from already archived images."""
import csv,html
from pathlib import Path
from PIL import Image
rows={x['path']:x for x in csv.DictReader(open('sources.tsv'),delimiter='\t') if x['sha256']}
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Which event does the Moon date? · Four herbals</title>
<style>
*{box-sizing:border-box}body{max-width:1120px;padding:2.4em 4%;margin:auto;background:#faf8f2;color:#25322b;font:18px/1.5 Georgia,serif}h1,h2{line-height:1.13;font-weight:500;letter-spacing:-.025em;margin:.45em 0}h1{font-size:clamp(2rem,4vw,3rem)}h2{font-size:1.8rem}p{max-width:74ch;margin:.7em 0 1.15em}a{color:#115e4a;text-underline-offset:.2em}a:hover{color:#8e3020}section{border-top:1px solid #d5c7b1;padding:1.2em 0;margin-top:1.7em}nav,figcaption,.k{font:500 15px/1.65 system-ui,sans-serif}.k{color:#8e3020;text-transform:uppercase;letter-spacing:.11em;font-size:.8rem}nav{display:flex;flex-wrap:wrap;gap:.45em 1.5em}.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1.4em;margin-top:1.3em}figure{margin:0}img{background:#e8dfd0;width:100%;display:block}figcaption{margin-bottom:.55em}figure a img{margin-bottom:.35em}.row.ink{grid-template-columns:repeat(auto-fit,minmax(min(360px,100%),1fr))}a:focus-visible{outline:2px solid #934028}small{font-size:15px}details{margin:.65em 0}summary{cursor:pointer;color:#115e4a}ol{columns:3;font:14px/1.8 system-ui,sans-serif}@media(max-width:700px){ol{columns:1}}
</style>
<main><div class=k>Four medical herbals · around 1400 to 1448</div><h1>Which event does the Moon date?</h1>
<p>Florence and Pavia separate plant portraits from their uses. The same numbers appear beside the pictures and again in red above the remedies. Follow three entries into their separate text sections, then compare Bologna and Venice. Select any picture to inspect the full page.</p>
<nav><a href="#61">61 · Conception</a><a href="#43">43 · Snakebite</a><a href="#46">46 · Swelling</a><a href="#19">19 · Eye injury</a><a href="#all">All scans</a></nav>
<p><small><a href="findings.md">Dates, locations and evidence</a> · <a href="check.md">Independent Latin reading</a> · <a href="sources.tsv">Sources and checksums</a></small></p>''']
details = {
 ('firenze',120):(940,385,2720,1090),
 ('firenze',121):(350,392,2110,1255),
 ('firenze',126):(965,735,2700,1650),
 ('pavia',108):(120,590,1150,995),
 ('pavia',109):(200,525,1270,910),
 ('pavia',113):(225,1185,1310,1640),
 ('marciana',82):(80,90,1270,900),
}
for (city,num),box in details.items():
 preview='derived/cartafilagine.jpg' if city=='marciana' else f'derived/{city}-{num}-detail.jpg'
 with Image.open(f'originals/{city}/{num:04}.jpg') as photo:
  photo.crop(box).save(preview,quality=95)
names={'pavia':'Pavia · Aldini 211','firenze':'Florence · BL 2 106','marciana':'Venice · Lat. VI, 59','bologna':'Bologna · Aldrovandi 153'}
def row(spec,ink=False):
 out.append('<div class="row '+('ink' if ink else '')+'">')
 for city,num,folio in spec:
  path=f"originals/{city}/{num:04}.jpg" if city!='bologna' else "originals/bologna/aldrovandi-153-24r.jpg"
  if ink:
   preview=('derived/cartafilagine.jpg' if city=='marciana' else f'derived/{city}-{num}-detail.jpg')
  else:
   preview=f'derived/{city}-{num}-plate.jpg'
   with Image.open(path) as a:
    a.thumbnail((960,1330)); a.save(preview,quality=91)
  title=names[city]+' · '+folio
  remote=html.escape(rows[path]['url'])
  out.append(f'<figure><figcaption>{title}</figcaption><a href="{path}"><img loading="lazy" src="{preview}" alt="{title}"></a><small><a href="{path}">Full page</a> · <a href="{remote}">Library ↗</a></small></figure>')
 out.append('</div>')
def section(n,title,text):
 out.append(f'<section id="{n}"><div class=k>Entry {n}</div><h2>{title}</h2><p>{text}</p>')
section(61,'When to gather Ystatoris','The woman is to eat the herb for fifteen days. A separate use promises protection to anyone carrying it. Then the Florence text specifies picking when the Moon is in Taurus or Gemini. Compare the last three lines in Pavia, where the corresponding sign names cannot be confirmed.')
row([('firenze',71,'32r'),('pavia',66,'[31]r')])
row([('firenze',126,'59v'),('pavia',113,'[54]v')],True)
out.append('</section>')
section(43,'Taurus appears again','A snakebite treatment and protection from snakes are followed by a gathering instruction for May with the Moon in Taurus. In each text, look at the second line from the bottom. The last line names a habitat.')
row([('firenze',53,'23r'),('pavia',48,'[22]r')])
row([('firenze',120,'56v'),('pavia',108,'[52]r')],True)
out.append('</section>')
section(46,'Three ways to count days','The hand-shaped root, three pairs of leaves and three red flowers recur in all three pictures of <i>Palma Christi</i>. Only Bologna places this recipe directly below its picture. The swollen limb is treated for ten days and the cold body for fifteen. The closing instruction gives lunar day ten in May for picking.')
row([('firenze',56,'24v'),('pavia',51,'[23]v'),('bologna',24,'24r')])
row([('firenze',121,'57r'),('pavia',109,'[52]v')],True)
out.append('</section>')
section(19,'A spring harvest in Venice','In a separate work, Roccabonella gives the picture and the directions on opposite faces of one leaf. After an eye remedy, look below the red paragraph sign in the right column for <i>luna crescente</i>, the waxing Moon.')
row([('marciana',81,'19r'),('marciana',82,'19v')])
row([('marciana',82,'19v · detail')],True)
out.append('</section><section id="all"><h2>All scans</h2><p>Numbers count the digital images, including covers. Foliation in Pavia and Venice follows each library’s index. Bologna is represented by the exhibition page above.</p>')
for city in ['firenze','pavia','marciana']:
 items=sorted((path,d) for path,d in rows.items() if path.startswith('originals/'+city+'/0') and path[-8:-4].isdigit())
 out.append(f'<details><summary>{names[city]} · {len(items)} images</summary><ol>')
 for path,d in items:
  label=html.escape(d['version_or_scope'].split(', ')[-1].replace('Carta: ',''))
  out.append(f'<li><a href="{path}">{label}</a> · <a href="{html.escape(d["url"])}">Library ↗</a></li>')
 out.append('</ol></details>')
out.append('</section></main></html>')
Path('index.html').write_text('\n'.join(out))
