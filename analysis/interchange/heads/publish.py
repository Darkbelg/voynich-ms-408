from build import *
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
sys.path.insert(0,str(root.parent))
from typography import md
content=md.render((root/'README.md').read_text())
panels=' · '.join(f'<a href="{d["file"]}">{i}</a>' for i,d in enumerate(read('plates.tsv'),1))
html="""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MS 408 · The upper loops of the tall pair</title>
<link rel="stylesheet" href="../../font/forms.css">
<style>
.forms{font:normal max(1em,1.9rem)/.95 "MS 408 Forms";vertical-align:-.08em;letter-spacing:normal;white-space:nowrap}
body{margin:auto;max-width:870px;background:#faf9f5;color:#282822;font:18px/1.53 Georgia,serif;padding:20px}
header{font:600 14px/1.6 system-ui,sans-serif;letter-spacing:.08em;color:#804b2e;border-bottom:1px solid #c8c9bc;padding-bottom:15px}
h1,h2{color:#203e39;line-height:1.15;font-weight:500;letter-spacing:-.02em}h1{font-size:clamp(34px,5vw,47px)}h2{font-size:30px;margin-top:1.45em}
a{color:#006457;text-underline-offset:3px}a:hover{color:#913e20}img{max-width:100%;display:block;height:auto;margin:auto}
table{width:100%;font:15px/1.45 system-ui,sans-serif;border-collapse:collapse}
th{text-align:left;background:#eeede5}th,td{padding:9px 5px;border-bottom:1px solid #d5d4c8}code{overflow-wrap:anywhere}
@media (max-width:500px){table{font-size:12px}body{padding:12px}}
</style><body><header>BEINECKE MS 408 &nbsp; / &nbsp; <a href="../index.html">THE ORIGINAL COMPARISON</a></header>"""+content+'<p>Open a panel of upper details &nbsp; '+panels+'</p></body></html>'
class Check(HTMLParser):
 def handle_starttag(self,t,attrs):
  for k,v in attrs:
   if k in ('href','src'):
    u=urlsplit(v)
    if not u.scheme and u.path:assert (root/unquote(u.path)).exists(),v
Check().feed(html)
for p in root.glob('*.md'):
 Check().feed(md.render(p.read_text()))
for f,k in [('details.tsv','image'),('adjacent.tsv','file'),('plates.tsv','file')]:
 for d in read(f):assert sha(root/d[k])==d['sha256']
(root/'index.html').write_text(html)
print('All local references and image hashes checked.')
