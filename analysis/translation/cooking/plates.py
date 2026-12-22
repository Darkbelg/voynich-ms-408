"""Write the selected photographic passages and expanded dictionary renderings."""
from test import *
from PIL import Image,ImageFont,ImageDraw
from html import escape
import re
book=books()

# anchor ink, window length
regions=[
 (7,(345,1510,2440,2540),[(7017024,10),(7012004,7),(7020011,7)],'The match is divided by a green stem on line 16. Compare the triangular heads on lines 12 and 18, one before and one after the hook.'),
 (46,(715,385,2610,1260),[(46011014,10),(46009012,10),(46005001,7),(46013005,6)],'On line 7 a cluster of blue petals divides two groups in just the same place. On line 6 six positions recur before the flower, then the right side changes. Compare lines 3 and 8. The descending eye after the first ring pair meets ink from below.'),
 (50,(720,300,2530,820),[(50002011,8),(50001015,7)],'An isolated hook with open space on either side interrupts the second line. Compare the triangular head on the first.'),
 (74,(700,390,2150,1020),[(74001010,15)],'The first five positions recur on f3r and f23v. A second double lobe before a bowl with one free slant is part of a longer indexed group here.'),
 (43,(820,1500,2260,2080),[(43014022,10)],'The second proposed vervain text. After five matching groups, the double lobe precedes a descending tail. The next group beyond the plant begins with a ring.'),
 (45,(235,710,1700,1240),[(45010009,10)],'The second seven-position agreement before a break has the same tail as f22r. The next group beyond the drawing changes.'),
 (167,(350,120,2430,1190),[(167001040,10),(167012010,9)],'Two versions on one page. A hook stands separately on line 1. On line 8 the index keeps it with the bowl and breaks before the ring.'),
 (180,(3020,1780,4440,2550),[(180023010,8)],'Compare the tightly joined shapes before and after the bowl on line 23. The low ring is part of a longer group.')]
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><title>Testing cook and boil</title>
<meta name="viewport" content="width=device-width, initial-scale=1"><link rel="stylesheet" href="../../font/forms.css"><style>
body{max-width:1120px;margin:auto;padding:2rem;color:#28231d;background:#fcf9f1;font:17px/1.5 system-ui} img{max-width:100%}a{color:#196160}article{display:flex;flex-wrap:wrap;gap:12px}section{border-bottom:1px solid #c8b99a;padding-bottom:2rem}div{background:white;padding:10px;overflow-x:auto;max-width:100%}b{color:#2c2317;font:40px/1.4 "MS 408 Forms";white-space:nowrap;display:block}small{display:block;color:#444}</style><h1>Testing “cook” and “boil”</h1>
<p>Inspect all seven same-line matches and the alternatives. Each card covers one continuous passage with the reading book’s indexed divisions. Select a photograph to enlarge it or a location to see the whole page. G13 is expanded. Spaces are hypotheses. No meaning is established.</p>''']
html.append('<nav>'+' · '.join(f'<a href="#s{n}">f{source[n]["yale_label"]}</a>' for n,*_ in regions)+'</nav>')
proof_runs=[]
cases=[]
def glyph(code,var=''):
    return book['variants'][var]['symbol'] if var and var in book['variants'] else book['key'][code]
for n,box,cards,note in regions:
    r=source[n]
    filename=f'detail-{n}-{box[1]}.png'
    with Image.open(c.ROOT/r['file']) as im:im.crop(box).save(HERE/filename)
    html.append(f'''<section id="s{n}"><h2>f{r["yale_label"]} · scan {n}</h2><p>{note}</p><p><a href="../../../{r["file"]}">Original photograph</a> · <a href="{r["yale_original_url"]}">Yale</a> · <a href="../../parallel/index.html#{n}">Visual book</a> · {box}</p><a href="{filename}"><img alt="f{r['yale_label']} manuscript detail" src="{filename}"></a><article>''')
    for start,length in cards:
        mm=next(l[i:i+length] for l in p[n] for i,m in enumerate(l) if m.ink==start)
        assert len(mm)==length and all(0<=m.box[0]-box[0] and m.box[2]<=box[2] and box[1]<=m.box[1] and m.box[3]<=box[3] and m.certain for m in mm)
        cases.append(loc(mm))
        signs=''.join(''.join(glyph(u[0],u[1]) for u in m.components) + (' ' if m.after else '') if m.components else glyph(m.base,m.strict)+(' ' if m.after else '') for m in mm).strip()
        proof_runs.append(signs)
        m=mm[0]
        html.append(f'<div id="i{start}"><a href="../../reading-book/index.html#{n}/{m.ink}/{m.part}">Line {m.line} · {m.ink}–{mm[-1].ink}</a><b>{escape(signs)}</b><small>Box {c.boxes(mm)}</small></div>')
    html.append('</article></section>')
html.append('</html>')
(HERE/'index.html').write_text('\n'.join(html))
save('plates',cases)
font=ImageFont.truetype(str(c.ROOT/'analysis/font/MS408Forms.ttf'),34,layout_engine=ImageFont.Layout.RAQM)
image=Image.new('RGB',(1160,76*((len(proof_runs)+1)//2)),'white')
drawer=ImageDraw.Draw(image)
for i,s in enumerate(proof_runs):
    drawer.text((12+580*(i%2),76*(i//2)+53),s,fill='black',font=font,anchor='ls')
image.save(HERE/'proof.png')
