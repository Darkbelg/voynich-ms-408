"""Add location anchors to a local working copy. Preserve the tagged transcription."""
from pathlib import Path
import csv, hashlib
folder = Path(__file__).resolve().parent
src = folder / 'originals'
med = 'https://hispanicseminary.org/t%26c/med/'
uni = 'https://comedic.unizar.es/'
press = 'Hispanic Seminary of Medieval Studies'
gor = 'Bernardo de Gordonio, transcribed by John T. Cull and Cynthia Wasick, ' + press
catalog = 'Alberto del Río Nogueras, COMEDIC, Universidad de Zaragoza'
sources = [
  ('docs/text-gor.htm', med+'docs/text-gor.htm', gor, 'GOR, Sevilla 1495, tagged transcription', 'lines 28–32, 18470–75, 19908–09, 28610–30, 28743–29202 and 32227–34'),
  ('med-index.htm', med+'textconc-en.htm',press, 'Text and concordances, English index', 'lines 905–939'),
  ('images/logo-bottom.gif',med+'images/logo-bottom.gif',press,'Background','transcription and index'),
  ('images/ysop.png',med+'images/ysop.png',press,'Index illustration','image in index'),
  ('text.css',med+'text.css',press,'Stylesheet','tagged edition'),
  ('conc.css',med+'conc.css',press,'Stylesheet','index'),
  ('sorttable.js',med+'sorttable.js','Stuart Langridge, distributed by '+press,'SortTable v2, 2007-04-07','index'),
  ('comedic.html',uni+'index/read/id/33',catalog,'2019-03-15 DOI 10.26754/uz_comedic/comedic_33','lines 115 and 134, catalogue lead only'),
  ('imagenes/2006_vertical.jpg',uni+'imagenes/2006_vertical.jpg','Universidad de Zaragoza, COMEDIC','catalogue illustration','line 145'),
]
with (folder/'sources.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['local_path','original_url','author_institution','version','retrieved','sha256','locator'])
    for path,url,author,version,loc in sources:
        w.writerow(['originals/'+path,url,author,version,'2026-12-25',hashlib.sha256((src/path).read_bytes()).hexdigest(),loc])
original=(src/'docs/text-gor.htm').read_text('ascii').splitlines(keepends=True)
assert 'troci' in original[28620-1] and 'llante' in original[32229-1]
for n in [18470,19908,25917,28485,28610,28618,28624,*range(28743,29203),32227]:
    original[n-1]=f'<span class="anchor" id="L{n}"></span>'+original[n-1]
# Preserve the original line breaks, including breaks inside words. Add a navigation bar.
s=''.join(original).replace('../text.css','originals/text.css').replace('../images/logo-bottom.gif','originals/images/logo-bottom.gif')
s=s.replace('</HEAD>','''<style>div[style*="350px"]{height:auto!important;overflow:visible!important;
width:max-content;max-width:95vw;font-size:19px;line-height:1.55} .anchor{scroll-margin:90px}
.anchor:target::before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;
background:#077067;margin-right:5px} nav{position:sticky;top:0;padding:13px;
font:16px/1.6 system-ui;background:#f8f6ef} nav a{margin-right:12px;color:#07564d}td:first-child{width:3px}
</style></HEAD>''')
pos=s.index('<TABLE')
s=s[:pos]+'''<nav>GOR 1495 &nbsp; <a href="#L18470">Syrup</a> <a href="#L19908">Cypress twice</a>
<a href="#L28485">Chapter XIII</a> <a href="#L28610">Hot cause</a>
<a href="#L28624">Cold cause</a> <a href="#L32227">Four juices</a>
<a href="originals/docs/text-gor.htm">Unchanged transcription</a></nav>'''+s[pos:]
(folder/'reader.html').write_text(s,'ascii')
