"""Generate the three passages in an offline reading view of the existing extraction."""
from pathlib import Path
import re,html
here=Path(__file__).parent
txt=here.parent/'derived'/'BissonAldobrandino.txt'
lines={a:b for a,b in (s.split(': ',1) for s in txt.read_text().splitlines() if ': ' in s)}
page="""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Oxford, Canon. Misc. 388 · Three passages on timing</title>
<style>
*{box-sizing:border-box}body{max-width:820px;margin:auto;padding:32px max(5%,20px);color:#2e2a21;background:#fcfaf5;font:17px/1.53 Georgia,serif}nav,aside,small,footer,article a,.line span{font:15px/1.5 system-ui,sans-serif}
h1,h2{font-weight:normal;line-height:1.16;margin:.35em 0}h1{font-size:clamp(34px,6vw,52px)}h2{font-size:30px}
a{color:#145c63;text-underline-offset:3px}nav{display:flex;flex-wrap:wrap;gap:12px;padding:15px 0}small{color:#944827;font-weight:600;letter-spacing:.03em}
article,footer{margin-top:30px;padding:25px 0 0;border-top:1px solid #d6cebc}
aside{padding:10px 16px;border-left:3px solid #a3542f;color:#5a3626;background:#f4ede3;margin:16px 0}
.line{display:grid;grid-template-columns:58px 1fr;padding:6px;scroll-margin-top:15px}.line:target{background:#ffedaf}
.line span{font-weight:bold;color:#97432a}article a{font-size:13px}mark{background:#f8e6b9;color:inherit}footer{margin-bottom:20px}
</style>
<small>OXFORD &nbsp; / &nbsp; BODLEIAN &nbsp; / &nbsp; CANON. MISC. 388</small>
<h1>What starts the count?</h1>
<p>Three passages from the Latin <i>Régime du corps</i> in Sebastiano Bisson’s edition. The full Moon, the Sun’s annual course and an expected birth each supply a different time reference.</p>
<nav><a href="#cupping">Cupping</a><a href="#seasons">Zodiac and seasons</a><a href="#birth">Herbal bath</a><a href="../derived/BissonAldobrandino.txt">Full saved text</a></nav>
<aside>These are excerpts from a searchable extraction of the edition. No photograph of the manuscript was available for checking the letters or layout. Blue links identify lines in the saved extraction. Bracketed folio references come from the edition. The gold highlights are ours.</aside>"""
for key,title,loc,summary,start,end in [
('cupping','When the Moon is full','6vb–7ra · Edition p. 61','The author recommends cupping at the full Moon, when he believed the limbs held more humours.',995,998),
('seasons','The zodiac and the seasons','11ra–b · Edition p. 71','An aloe preparation ends one chapter. The next describes the Sun passing through twelve signs. The extracted list puts Libra before Virgo. The seasonal groups that follow place Virgo first. The discrepancy needs checking against a photograph.',1131,1136),
('birth','Fifteen or twenty days before delivery','13rb–vb · Edition p. 76','The author gives directions for a daily bath with mallow, violets, linosa, barley and chamomile as childbirth approaches. The passage presupposes an expected date. It gives no rule to compute that date from the Moon.',1185,1192)]:
 page+=f'<article id="{key}"><small>{loc}</small><h2>{title}</h2><aside>{summary}</aside>'
 for n in range(start,end+1):
  line=html.escape(lines[f'L{n}'])
  line=re.sub(r'&lt;sup&gt;([0-9]+)&lt;/sup&gt;',r'<sup>\1</sup>',line)
  line=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',line)
  line=re.sub(r'\*(.*?)\*',r'<em>\1</em>',line)
  line=re.sub(r'(\[\d+[rv][ab]\])',r'<span>\1</span>',line)
  line=re.sub(r'(quando luna est plena|per xii signa|per dies XV vel XX)',r'<mark>\1</mark>',line)
  page+=f'<div class="line" id="L{n}"><a href="#L{n}">L{n}</a><div lang="la">{line}</div></div>\n'
 page+=f'<a href="#top">Back to top</a> · <a href="https://tradlat.irht.cnrs.fr/IMG/pdf/BissonAldobrandino.pdf#page={loc.split()[-1]}">IRHT edition, online</a></article>'
page+='''<footer><b>On the text</b> · <a href="../derived/BissonAldobrandino.txt">Bisson’s edition, offline</a>, lines L662–667, explains that he transcribed Part I in full, selected from the rest and expanded abbreviations. <a href="../findings.md">Study notes</a> · <a href="../originals/MS_Canon_Misc_388.xml">Bodleian catalogue record</a> · <a href="https://github.com/bodleian/medieval-mss/blob/f0619e79324bbccce847318f2a3efb28d7deab6d/collections/Canon_Misc/MS_Canon_Misc_388.xml">Oxford online</a>.
<p><b>Origin remains open.</b> Françoise Fery-Hue’s 2025 abstract allows northern Italy or southern France. It describes a second, very different Latin version in Paris, BnF Latin 10240. See the <a href="originals/feryhue.html">archived abstract</a> or <a href="https://www.sciencia.cat/db/imatges.htm?bib=37085">Sciència.cat</a>. <a href="sources.tsv">Retrieval log</a>.</p></footer></html>'''
(here/'index.html').write_text(page)
