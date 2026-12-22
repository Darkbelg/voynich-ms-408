"""One-file illustrated extract. The working book remains the editor."""
from pathlib import Path
from base64 import b64encode
from io import BytesIO
from html import escape
import json
from PIL import Image

OUT=Path(__file__).resolve().parent
BOOK=OUT.parents[1]
ROOT=BOOK.parents[1]
FONT=BOOK.parent/'font'
data=json.loads((BOOK/'readings.js').read_text().removeprefix('const manuscript=').strip().rstrip(';'))
if any('edition20' in p for p in data['pages']):
    from ..carry.previous import restore
    restore(data,'edition20')
def encode(b):
    return b64encode(b).decode()
def card(s,a,b,extra=16):
    p=data['pages'][s-1]
    allmarks=[m for _,_,groups in p['lines'] for *_,ms in groups for m in ms]
    assert len(allmarks)==len(p['evidence'])
    marks=[(m,e) for m,e in zip(allmarks,p['evidence']) if a<=m[0]<=b]
    assert marks[0][0][0]==a and marks[-1][0][0]==b
    x,y,r,t=[f(m[5][i] for m,_ in marks) for i,f in enumerate((min,min,max,max))]
    rect=(x-12,y-14,r+12,t+extra)
    src=ROOT/p['source']
    with Image.open(src) as im:
        crop=im.crop(rect)
        buf=BytesIO()
        crop.save(buf,format="PNG")
    run=''
    for (ink,g,v,*_),e in marks:
        k=v or g
        glyph=data['variants'].get(k,{}).get('symbol') or data['key'].get(g,'?')
        run+=escape(glyph)
        if ink!=b and e and e[0] in ('space','stop'):
            run+=f'<span class="{e[1]}">{"·" if e[0]=="space" else "¶"}</span>'
    return f"""<figure><figcaption><b>f{p['label']}</b> · Ink {a}–{str(b)[-3:]}</figcaption>
<img alt="Writing on f{p['label']}" width="{crop.width}" height="{crop.height}" src="data:image/png;base64,{encode(buf.getvalue())}">
<div class="forms">{run}</div><small>Pixels {rect[0]}, {rect[1]} to {rect[2]}, {rect[3]} ·
<a href="{src.as_uri()}">Local TIFF</a> · <a href="{p['yale']}">Yale</a></small></figure>"""
font=(FONT/'forms.css').read_text().replace('MS408Forms.ttf','data:font/ttf;base64,'+encode((FONT/'MS408Forms.ttf').read_bytes()))
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Where does a word end? · MS 408</title><style>"""+font+"""
*{box-sizing:border-box}body{max-width:1080px;padding:3vw;margin:auto;background:#faf9f5;color:#202d29;font:17px/1.53 system-ui}
main{max-width:100%}header,section{padding:1.2em 0;border-bottom:1px solid #c8c8bc}
h1,h2{font:500 clamp(31px,4vw,48px)/1.07 Georgia,serif;margin:.36em 0}h2{font-size:clamp(25px,3vw,34px)}
p{max-width:76ch}b,a{color:#075749}small{font-size:13px;color:#565c54}figure{padding:14px;background:white;margin:0;border:1px solid #deded4;border-radius:6px;min-width:0}
img{display:block;width:auto;max-width:100%;height:auto;margin:14px auto 0}
div.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.forms{font:400 clamp(22px,3.8vw,40px)/1.8 'MS 408 Forms',serif;text-rendering:geometricPrecision;white-space:nowrap;overflow-x:auto;text-align:center}
.forms span{color:#00604f;padding:0 .12em}.forms .tentative{color:#936337;text-decoration:underline dotted}
@media(max-width:820px){div.pair{grid-template-columns:1fr}.forms{font-size:clamp(21px,7vw,39px)}}
</style><main><header><small>MS 408 &nbsp; / &nbsp; READING BOOK &nbsp; / &nbsp; EDITION 20</small>
<h1>Where does a word end?</h1>
<p>Try a space where the same group ends in several passages and the ink leaves room. Look at the feet of the signs when high strokes overlap. Test a sentence ending separately.</p>
<p><b>·</b> marks a proposed word space. An underlined dot is tentative. <b>¶</b> marks a proposed sentence ending. A question mark keeps an unclear reading open.</p></header>"""
for key,title,note,left,right in [
('onecurl','One extra curl between the same neighbours','Read the middle group with the extra curl on f80r. It starts 24–29 pixels from the preceding pocket and sits just 5 pixels from the bar. Both groups leave a clear gap before the next tall pair. Whether the curl is a prefix remains open.',(196,196047006,196047016),(145,145026001,145026012)),
('looporshaft','The same beginning can lead to different endings','After the bar and ring, the readers saw a possible descending loop on f93r and a tall shaft on f66r. On f66r the clearest gap comes after the shaft. I moved the tentative dot there.',(167,167017010,167017014),(119,119014001,119014007)),
('tinypoint','A dot beside a loop','The speck in the middle gap on f116r is closer to the loop below. Compare the wider gap on f94r. Neither passage tells us that a sentence has ended. Keep the space for now.',(205,205021028,205021039,69),(169,169002018,169002029))]:
    href=(BOOK/'index.html').as_uri()+'?divisions#compare/'+key
    html+=f'<section><h2>{title}</h2><p>{note}</p><div class="pair">{card(*left)}{card(*right)}</div><p><a href="{href}">Inspect and edit these passages in the reading book</a></p></section>'
html+="""<p>This snapshot contains its photographs and font. The editable book and full TIFF files need the project on this computer. The photographs are details of ordinary Yale colour scans. These are working divisions. We have no translation yet.</p></main>
<script>if(location.protocol==='http:'||location.protocol==='https:')for(const a of document.links)if(a.protocol==='file:')a.href=location.origin+a.href.slice('"""+ROOT.as_uri()+"""'.length)</script></html>"""
(OUT/'read.html').write_text(html)
