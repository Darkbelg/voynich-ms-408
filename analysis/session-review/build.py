"""Render the session review with offline illustrations and check local references."""
import csv
import hashlib
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote
from markdown_it import MarkdownIt

base = Path(__file__).resolve().parent
chapters = [
    ('README', 'Interpretation'), ('passage', 'Twelve shared shapes'),
    ('sessions', 'Session register'), ('book-and-place', 'Book, place and date'),
    ('ink', 'Reading the ink'), ('patterns', 'Repeated writing'),
    ('plants', 'Plants and qualities'), ('vessels', 'Canisters and recipes'),
    ('body-and-sky', 'Bodies and the sky'), ('proposals', 'Proposed readings'),
    ('reader-a', 'A · Vessels and figures'), ('reader-b', 'B · Vessels and figures'),
    ('reader-c', 'C · Three lines on f88v'), ('reader-d', 'D · Three lines on f88v')
]
groups = {1:'Synthesis', 4:'Evidence', 11:'Independent observations'}
keys = {name+'.md': ('interpretation' if name=='README' else name) for name,_ in chapters}
md = MarkdownIt('commonmark', {'html':True}).enable('table')
# Enlarge the short forms in prose and tables without resizing punctuation,
# G-codes or literal source snippets.
with (base.parent/'parallel/groups.tsv').open() as f:
    signs = ''.join(r['symbol'] for r in csv.DictReader(f, delimiter='\t'))
form_run = re.compile('['+re.escape(signs+'◬⚀⚁⚂₁₂')+']+')
def render_text(tokens, idx, options, env):
    text = md.renderer.text(tokens, idx, options, env)
    return form_run.sub(r'<span class="forms">\g<0></span>', text)
md.renderer.rules['text'] = render_text
header = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>What can we read in MS 408? · Session review</title>
<link rel="stylesheet" href="../font/forms.css">
<style>
:root {--paper:#fbf9f3;--ink:#212c2a;--quiet:#50615a;--red:#984127;--green:#006253;--rule:#d8d6c9}
*{box-sizing:border-box}
body{margin:0 auto;background:var(--paper);color:var(--ink);font:17px/1.63 "MS 408 Forms",system-ui,sans-serif;max-width:1320px;display:grid;grid-template-columns:260px minmax(0,1fr)}
aside{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:2.8rem 1.4rem 2rem 1.6rem}
main{width:100%;max-width:990px;min-width:0;padding:0 clamp(25px,5vw,80px);border-left:1px solid var(--rule)}
section{padding:3rem 0 3.8rem;scroll-margin-top:0}
section+section{border-top:2px solid var(--ink)}
h1,h2,h3,.name{font:normal 2.05rem/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.02em;margin:2.2rem 0 1rem;text-wrap:balance}
h1{font-size:clamp(2.4rem,4.2vw,3.8rem);margin:.55rem 0 1.5rem;line-height:1.06}
h3{font-size:1.65rem}
p,li{overflow-wrap:anywhere}
h1+p{font:1.34rem/1.47 Georgia,'Times New Roman',serif}
h1+p strong{font-weight:normal}
strong{font-weight:650}
.forms{font:1.75em/.9 "MS 408 Forms",sans-serif;vertical-align:-.08em}
p{margin:1rem 0}
a{color:var(--green);text-underline-offset:.18em;text-decoration-thickness:1px;text-decoration-color:#649d91}
a:hover,a:focus{color:var(--red);text-decoration-color:currentColor}
li{margin:.75rem 0;padding-left:.2rem}
ul,ol{padding-left:1.25rem}
li::marker{color:var(--red);font-weight:600}
nav a,.name{display:block;color:var(--ink);text-decoration:none}
.name{margin:0;font-size:1.95rem}
aside small{font-size:.84rem;color:var(--quiet)}
nav a{font-size:.89rem;line-height:1.4;padding:.33rem .2rem .33rem 0;display:flex;align-items:baseline}
nav a[aria-current]{color:var(--green);font-weight:700}
nav span{color:var(--red);font-size:.72rem;min-width:1.65rem;font-variant-numeric:tabular-nums}
nav h2,.locator,footer{font:650 .71rem/1.45 system-ui,sans-serif;letter-spacing:.11em;text-transform:uppercase;color:var(--red)}
nav h2{margin:1.5rem 0 .45rem;border-top:1px solid var(--rule);padding-top:.75rem}
.locator,footer{display:flex;justify-content:space-between;align-items:baseline;gap:1em}
.locator a,footer a{color:var(--quiet);text-decoration:none}
footer{padding-top:1.4rem;margin-top:2.8rem;border-top:1px solid var(--rule)}
img{display:block;width:100%;height:auto}
p img{margin:1.6rem auto}
a:has(img){display:block;cursor:zoom-in}
.scroll{overflow:auto;max-width:100%;margin:1.5rem 0 1.7rem}
table{width:100%;border-collapse:collapse;text-align:left;font-size:.93rem;line-height:1.5}
th,td{padding:.75rem .68rem;vertical-align:top;overflow-wrap:anywhere;border-bottom:1px solid var(--rule)}
th{color:var(--quiet);font-size:.82rem;background:#efeee5}
table.photos{table-layout:fixed}table.photos td{padding:.45rem}
.photos td:has(img){border-bottom:0}
#sessions td:first-child{width:16%}
#sessions td:nth-child(2){width:25%}
code{font: .91em "MS 408 Forms",ui-monospace,monospace}
pre{overflow:auto;background:#efeee5;padding:1.25rem;line-height:1.4}
summary{cursor:pointer;color:var(--green)}
.quick{display:none}
@media (max-width:950px){
body{display:block;font-size:16px}
aside{position:static;max-height:none;padding:1.3rem 6vw}
.name{font-size:1.5rem}
aside small{display:none}
nav{display:grid;grid-template-columns:1fr 1fr;gap:0 .7rem}
nav h2{grid-column:1/-1;margin:.75rem 0 .2rem}
nav a{font-size:.84rem}nav a span{min-width:1.4rem}
main{border:0;padding:0 6vw}
section{padding-top:1.5rem;scroll-margin-top:2.6rem}
.quick{display:flex;justify-content:space-between;position:sticky;top:0;background:var(--paper);font-size:.83rem;padding:.55rem 6vw;border-block:1px solid var(--rule);z-index:5}
.quick a{text-decoration:none}
h1{font-size:2.45rem}h2{font-size:1.85rem}
table:not(.photos){min-width:580px}
}
@media (max-width:570px){
nav a{font-size:.78rem}
nav span{display:none}
h1{font-size:2.18rem}
h1+p{font-size:1.2rem}
.photos td,.photos th{font-size:.77rem;padding:.35rem}
section .locator,footer{font-size:.63rem}
}
@media print{
aside,.quick,footer,.locator a{display:none}
body{display:block;background:white;font-size:10pt}
main{border:0;padding:0}
section{break-before:page;border:0!important;padding:0}
h1{font-size:26pt}h2{font-size:18pt}
h1,h2,h3{break-after:avoid}
h1+p{font-size:13pt}
a{color:inherit;text-decoration:none}
tr, img{break-inside:avoid}
table{font-size:9pt}
.scroll,pre{overflow:visible}
pre{white-space:pre-wrap}
}
</style></head><body>
<aside id="contents"><a href="#interpretation" class="name">Voynich MS 408</a><small>Review · 20 December 2026</small><nav aria-label="Chapters">"""
end = """</main>
<script>
const chapters = Array.from(document.querySelectorAll('main section'));
const links = Array.from(document.querySelectorAll('nav a'));
let before = -1;
function markChapter(){
 let i = 0;
 while(i+1<chapters.length && chapters[i+1].getBoundingClientRect().top<=100) i++;
 if(i===before)return;
 if(before>=0)links[before].removeAttribute('aria-current');
 links[i].setAttribute('aria-current','location');
 before=i;
}
window.addEventListener('scroll',markChapter,{passive:true});
window.addEventListener('load',markChapter);
markChapter();
</script></body></html>"""
nav,body = [],[]
for num, (name,title) in enumerate(chapters,1):
    if num in groups:
        category = groups[num]
        nav.append(f'<h2>{category}</h2>')
    filename=name+'.md'
    anchor=keys[filename]
    nav.append(f'<a href="#{anchor}"><span>{num:02}</span>{escape(title)}</a>')
    html=md.render((base/filename).read_text())
    for file,target in keys.items():
        html=html.replace('href="'+file+'"','href="#'+target+'"')
    html=html.replace('href="index.html">Illustrated report','href="#contents">Contents')
    html=re.sub('<img src="([^"]+)"([^>]+)/>',r'<a href="\1"><img src="\1"\2/></a>',html)
    def table(match):
        cl = ' class="photos"' if '<img ' in match[0] else ''
        return f'<div class="scroll"><table{cl}>'+match[1]+'</table></div>'
    html=re.sub(r'<table>(.*?)</table>',table,html,flags=re.S)
    body.append(f'<section id="{anchor}"><div class="locator"><span>{num:02} &nbsp; / &nbsp; {category}</span><a href="{filename}">Markdown ↗</a></div>')
    body.append(html)
    following=''
    if num<len(chapters):
        f,t=chapters[num]
        following=f'<a href="#{keys[f+".md"]}">{escape(t)} →</a>'
    body.append(f'<footer><a href="#contents">↑ Contents</a>{following}</footer></section>')
middle='</nav></aside><div class="quick"><a href="#contents">☰ &nbsp; Contents</a><a href="#interpretation">MS 408</a></div><main>'
output='\n'.join([header,*nav,middle,*body,end])

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs=[]
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids
            self.ids.add(attrs['id'])
        for key in ['href','src']:
            if key in attrs:
                self.refs.append(attrs[key])
check=Check()
check.feed(output)
bad=[]
local=0
for ref in check.refs:
    parts=urlsplit(ref)
    if parts.scheme or parts.netloc:
        continue
    local+=1
    if parts.path:
        if not (base/unquote(parts.path)).exists(): bad.append(ref)
    elif unquote(parts.fragment) not in check.ids:
        bad.append(ref)
assert not bad,sorted(set(bad))
with (base/'views.tsv').open() as source:
    for row in csv.DictReader(source,delimiter='\t'):
        assert hashlib.sha256((base/row['view']).read_bytes()).hexdigest()==row['sha256']
(base/'index.html').write_text(output)
print(len(chapters),'chapters;',local,'local references;',len(check.refs)-local,'external references;',output.count('<img '),'illustrations')
