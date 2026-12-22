"""Publish original-pixel details for five passages. No source changes."""
from test import (Counter,defaultdict,save,source_titles,source_row,eligible,brief,span,
                  pages,pgs,other,herbs,count_series,spells,tokens,TARGET,ix,reversals,
                  ROOT,HERE,book,table)
from PIL import Image
from itertools import groupby
from html import escape

regions=[
 (7,(330,530,1420,1140),[700304,700402,700404,700405,700503,700504,700602],'One possible ordering of three, roots, leaves, four, leaves, roots. Two runs compete for the first leaves.'),
 (43,(330,310,2100,900),[4300108,4300110,4300207,4300210],'The first proposed amount returns with one and two free slants. Compare the hook on line 1.'),
 (50,(735,290,2550,935),[5000105,5000204,5000205,5000508,5000509,5000702,5000902],'Check the gap on either side of the hook on line 2. Compare the consecutive copies on line 5 and the endings on lines 6 and 7.'),
 (190,(345,2890,2560,3420),[19004512,19004602,19004603,19004606,19004609,19004701],'Six counts at the end of one entry. The first ends differently. The final two have open cups before the slants.'),
 (194,(375,1285,2555,1760),[19402204,19402207,19402209,19402211,19402305,19402308],'The last two counts both follow the start of a new red star.'),
 (190,(340,1125,2555,1535),[19001602,19001604,19001606,19001607,19001611,19001703,19001802,19001803,19001805,19001809],'The ten pairs land inside longer groups. A new star stands beside the final row.')]
html=['''<!doctype html><meta charset="utf-8"><title>Comparing quantities</title>
<link rel="stylesheet" href="../../font/forms.css"><style>
body{max-width:1100px;margin:auto;padding:2rem;color:#27211b;background:#fffcf6;font:17px/1.5 system-ui} img{max-width:100%}a{color:#196160}article{display:flex;flex-wrap:wrap;gap:12px}section{border-bottom:1px solid #c8b99a;padding-bottom:2rem}div{background:white;padding:10px}b{font:40px/1.4 "MS 408 Forms";white-space:nowrap;display:block}small{display:block;color:#444}</style><h1>Comparing quantities</h1>
<p>Each photograph includes neighbouring lines. The cards pick out indexed groups in order, omitting intervening material. Select a group for the reading book. G13 is expanded. The terms in these comparisons remain untranslated.</p>''']
for n,box,ids,caption in regions:
    _,lab,local,url=source_row(n)
    file=f'detail-{n}-{box[1]}.png'
    with Image.open(ROOT/pgs[n]['source']) as im:im.crop(box).save(HERE/file)
    html.append(f'<section id="i{ids[0]}"><h2>f{lab} · scan {n}</h2><p>{caption}</p><p><a href="{local}">Original photograph</a> · <a href="{url}">Yale</a> · <a href="../../parallel/index.html#{n}">Visual book</a> · {box}</p><a href="{file}"><img alt="f{lab} manuscript detail" src="{file}"></a><article>')
    for w in ids:
        g=[m for m in pages[n] if m.word==w]
        assert g and all(0<=m.box[0]-box[0] and m.box[2]<=box[2] and box[1]<=m.box[1] and m.box[3]<=box[3] for m in g)
        signs=''.join(book['variants'][m.variant]['symbol'] if m.variant else book['key'][m.code] for m in g)
        m=g[0]
        html.append(f'<div><a href="../../reading-book/index.html#{n}/{m.ink}/{m.part}">{m.ink}–{g[-1].ink}</a><b>{escape(signs)}</b><small>{brief(g)}</small></div>')
    html.append('</article></section>')
(HERE/'index.html').write_text('\n'.join(html))
counts=Counter()
tests=[source_titles+['word','left','slants','right','ink','codes','boxes']]
for n,ms in pages.items():
    for fam,v,g in count_series(ms):
        if fam!='G8':continue
        i,j=g[0].i,g[-1].i
        left=ms[i-1].code if i and ms[i-1].word==g[0].word else '-'
        right=ms[j+1].code if j+1<len(ms) and ms[j+1].word==g[0].word else '-'
        counts[left,v,right]+=1
        if n in (190,194) and g[0].line in ([45,46,47] if n==190 else [22,23]):
            p=[m for m in ms if m.word==g[0].word]
            tests.append(source_row(n)+[p[0].word,left,v,right,span(p),brief(p),' / '.join(' '.join(map(str,m.box)) for m in p)])
save('slants.tsv',[['left','slants','right','n']]+[[*k,v] for k,v in sorted(counts.items())])
save('details.tsv',tests)
# Render the samples once for comparison with the guide in environments with libraqm.
from PIL import ImageFont,ImageDraw
import re
font=ImageFont.truetype(str(HERE/'../../font/MS408Forms.ttf'),40,layout_engine=ImageFont.Layout.RAQM)
all_runs=re.findall('<b>(.*?)</b>',(HERE/'index.html').read_text())
proof=Image.new('RGB',(960,90*((len(all_runs)+3)//4)),'white')
drawer=ImageDraw.Draw(proof)
for i,s in enumerate(all_runs):
    drawer.text((240*(i%4),90*(i//4)+60),s,fill='black',font=font,anchor='ls')
proof.save(HERE/'proof.png')
