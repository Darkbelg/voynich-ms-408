"""Generate a local illustrated reading with optional position marks below unmodified crops."""
import csv, re, hashlib
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from typography import md
D=Path(__file__).resolve().parent
def read(name):
    with open(D/name) as f:return list(csv.DictReader(f,delimiter='\t'))
views=read('views.tsv')
for d in views:
    assert hashlib.sha256((D/d['image']).read_bytes()).hexdigest()==d['sha256']
crops={d['first']:d for d in views if '-detail.' in d['image']}
# Midpoints of the additional cups reported by readers 10 and 12. X coordinates in original pixels.
spots={'139016029':[1631,1845.5,1864,2077],'139023005':[764,986,1005,1214.5],
       '139030015':[1720,1938,1959,2171.5],'142007015':[1625,1847.5,1868.5,2089],
       '85012012':[752.5,928,1116.5,1132],'135082002':[526,755,998,1015],
       '136052019':[1395.5,1637,1862,1886],'153003010':[614.5,812,1017,1038],
       '153010021':[977,1171,1342.5,1361]}
assert set(spots)=={s['start'] for s in read('long-sites.tsv')}
def illustrate(m):
    n=m[1]
    d=crops[n]
    text=m[0]
    if n not in spots:return text
    pct=[100*(x-int(d['x']))/int(d['width']) for x in spots[n]]
    assert min(pct)>0 and max(pct)<100
    ticks=''.join(f'<i aria-hidden="true" style="left:{x:.3f}%"></i>' for x in pct)
    return f'<span class="strip">{text}<span class="ticks">{ticks}</span></span>'
def render(file):
    html=md.render((D/file).read_text())
    html=re.sub(r'<a href="details/(\d+)-context.png"><img [^>]+></a>',illustrate,html)
    html=html.replace('href="tests.md"','href="#tests"').replace('href="README.md"','href="#main"')
    html=html.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    return html
main=render('README.md')
main=main.replace('<p><a href="index.html">Illustrated comparison with cup positions</a> · ', '<p>')
tools='''<div class="controls"><button type="button" aria-pressed="true" onclick="let hide=document.body.classList.toggle('hide');this.setAttribute('aria-pressed',String(!hide));this.innerText=hide?'Show cup positions':'Hide cup positions'">Hide cup positions</button><span>Each tick sits below an additional cup. The lighter tick marks the opening.</span></div>'''
main=main.replace('<p><strong>f77r, row 28.',tools+'<p><strong>f77r, row 28.')
main=main.replace('<h2>All nine locations','<h2 id="nine">All nine locations').replace('<h2>Did we find','<h2 id="results">Did we find')
assert main.count('class="ticks"')==11
doc='''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MS 408 · Do the same forms change places?</title>
<link rel="stylesheet" href="../font/forms.css">
<style>
.forms{font:normal max(1em,1.9rem)/.95 "MS 408 Forms";vertical-align:-.08em;letter-spacing:normal;white-space:nowrap}
*{box-sizing:border-box}body{margin:0 auto;background:#faf9f5;color:#282822;font:18px/1.53 Georgia,serif}
nav{display:flex;flex-wrap:wrap;gap:8px 26px;align-items:center;margin:auto;max-width:980px;padding:20px 24px;border-bottom:1px solid #c8c9bc;font:600 14px/1.45 system-ui,sans-serif}
nav b{margin-right:auto;letter-spacing:.1em;color:#804b2e}
article{max-width:980px;margin:auto;padding:18px 24px 44px}article+article{border-top:2px solid #b5b39f}
h1,h2,h3{line-height:1.15;text-wrap:balance;font-weight:500;letter-spacing:-.02em;color:#203e39}
h1{font-size:clamp(34px,5vw,53px);margin:18px 0 25px}h2{font-size:32px;margin-top:1.5em}h3{font-size:25px;margin-top:1.4em}
p,li{max-width:79ch}p+ul{margin-top:-6px}li{margin:9px 0}a{color:#006457;text-underline-offset:3px}
a:hover,a:focus{color:#913e20}strong{color:#202722}article>p:first-of-type{font-size:1.16em}
p:has(>a:first-child):not(:has(img)),.controls{font:15px/1.65 system-ui,sans-serif}
img{display:block;width:100%;height:auto;border-radius:3px}p:has(img){max-width:860px}
.strip{display:block;position:relative;padding-bottom:17px}
.ticks i{display:block;position:absolute;bottom:1px;transform:translateX(-50%);width:3px;height:13px;border-radius:1px;background:#a5360b}
.ticks i:first-child{background:#668d86}.hide .ticks{display:none}
.controls{padding:10px 0;display:flex;align-items:center;gap:14px;flex-wrap:wrap;color:#3b4b42}
button{color:white;background:#23554d;border:0;border-radius:5px;padding:10px 16px;font:600 14px system-ui;cursor:pointer}
button:hover{background:#143932}
.table{max-width:100%;overflow:auto}table{width:100%;font:15px/1.45 system-ui,sans-serif;border-collapse:collapse}
th{text-align:left;color:#22473d;background:#eeede5}th,td{padding:11px 9px;border-bottom:1px solid #d5d4c8}td:has(img){min-width:305px}
td:has(img) img{margin-top:5px}.table:has(.ticks) td:has(img){width:76%;min-width:420px}
pre{padding:1em;background:#ecebe2;font:14px/1.4 monospace}code{overflow-wrap:anywhere}
@media(max-width:650px){article{padding:8px 15px 32px}body{font-size:17px}table:has(img) tr,table:has(img) td,table:has(img) th{display:block;width:100%!important;min-width:0!important}table:has(img) td{padding:5px 0;border:none}table:has(img) tr{border-bottom:1px solid #c2c2b9;padding:5px 0}.table:has(.ticks) td:last-child:before{content:'Gaps in pixels   '}}
@media print{.controls,nav{display:none}tr,.strip,h2,h3{break-inside:avoid}h2,h3{break-after:avoid}.table{overflow:visible}body{font-size:12pt}}
</style>
<body><nav><b>BEINECKE MS 408</b><a href="#main">Comparison</a><a href="#nine">Nine passages</a><a href="#results">Evidence</a><a href="#tests">Further tests</a></nav>
<article id="main">'''+main+'''</article><article id="tests">'''+render('tests.md').replace('href="index.html"','href="#main"')+'''</article></body></html>'''
class Check(HTMLParser):
    def __init__(self):
        super().__init__();self.count=0;self.anchors=set();self.fragments=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.anchors.add(a['id'])
        for key in ('href','src'):
            if key in a:
                u=urlsplit(a[key])
                if u.scheme:continue
                if u.path:assert (D/unquote(u.path)).exists(),u
                elif u.fragment:self.fragments.add(u.fragment)
                self.count+=1
parser=Check()
parser.feed(doc)
assert not parser.fragments-parser.anchors
print('Verified',parser.count,'local references and',len(views),'crops')
(D/'index.html').write_text(doc)
