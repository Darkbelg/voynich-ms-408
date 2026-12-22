"""Generate a small static evidence sheet using the book’s sign keys and real crops."""
from html import escape
import re
import test as t
from test import HERE,table,strict,s,span
rows=t.load()
photos={p['crop'].split('.')[0]:p for p in table(HERE/'windows.tsv')}
def find(scan,first,last):
    for r in rows:
        if r.scan!=scan:continue
        pos=[m[0] for m in r.marks]
        if first in pos and last in pos:return r,pos.index(first),len(pos)-pos[::-1].index(last)
    raise ValueError(first)

def show(image,folio,first,last,note):
    p=photos[image]
    scan=int(p['scan'])
    r,a,b=find(scan,first,last)
    ms=r.marks[a:b]
    x,y,u,v=span(m[5] for m in ms)
    l,t0,w,h=map(int,p['box'].split())
    assert l<=x<u<=w and t0<=y<v<=h,(image,first)
    rect=(x-l,y-t0,u-x,v-y)
    codes=list(strict(ms))
    glyphs=[t.book['variants'].get(c,{}).get('symbol') or t.book['key'][re.sub('[a-z]$','',c)] for c in codes]
    cuts=[k-a for k in r.index if a<k<b]
    for k in sorted(cuts,reverse=True):glyphs.insert(k,' ')
    z=min(2.2,730/(u-x+28))
    width=round((u-x+28)*z)
    height=round((v-y+30)*z)
    left=round((14-rect[0])*z);top=round((15-rect[1])*z)
    html=f"""
    <article id="i{first}">
    <h3>{folio} · scan {scan} · ink {first}–{last}</h3>
    <a class="detail" href="{image}.png" title="Open the entire local window">
    <span style="display:block;width:{width}px;height:{height}px;overflow:hidden">
    <img alt="Photograph centred on ink {first} to {last}" src="{image}.png" style="width:{round((w-l)*z)}px;transform:translate({left}px,{top}px)"></span></a>
    <p class="forms">{''.join(glyphs)}</p>
    <p class="codes">{s(codes)}</p>
    <p>{escape(note)}</p>
    <p class="meta">x{x}–{u}, y{y}–{v} ·
    <a href="../../reading-book/index.html#{scan}/{first}/{ms[0][3]}">Reading book</a> ·
    <a href="{p['source']}">Local TIFF</a> · <a href="{p['url']}">Yale</a></p></article>
    """
    return html

entries=[
'Two neighbouring lines on f36v',
('72-1','f36v',72002011,72002018,'The first low oval is open or very pale at the top. Two tall shafts share a left return. A low arch, two free descending strokes and the returning bowl follow. After a box gap of 26 px, the triangle precedes an oval, a second pair of shafts, a ring and a high hook.'),
('72-1','f36v',72004001,72004009,'The initial ring closes. Two more shafts with a left turn, two free slants between arch and bowl, then 28 px before the triangle. After the linked ring, only one shaft reaches the row. Its upper arm crosses back left above two low feet under a bar. A ring and high hook finish the comparison. The line resumes beside the painted head.'),
('162-1','f88v · F019',162109001,162109003,'The two shafts have a free left tip and a filled upper right. Two pale short slants precede a faint returning bowl. Calling this the first part of either line on f36v would suppress a tip difference.'),
('175-2','f99r · F087',175125001,175125004,'Immediately above the fork beside the vessel. A low oval, two tall shafts with a free left tip, a ring and a high return from the foot. The preceding triangle on f36v is absent.'),
('178-1','f100v · F133',178103001,178103005,'Beside the short brown stock. One low ring, a single long shaft with a return above the bodies and a dark right eye, two cups under one bar, another ring, and a high hook above its angled foot. The hook is pale.'),
('7-1','f3r',7020013,7020018,'The first triangle descends to the ink below. An arm links it to a low ring. The single tall shaft and return, paired feet, second ring and high hook resemble the second line under comparison. The right eye is outlined more clearly than at F133.'),
('73-1','f37r',73001006,73001020,'A curl over paired cups, then arch, two free slants and bowl. A triangle leads into a ring, two shafts, another ring and a hook. Across a 62 px box gap stands the ring with one long shaft and a return, then two bridged cups, ring and hook. It has no triangle here. A third ring begins a short group with two shafts and a descending curl.'),
('53-1','f27r',53009022,53009027,'Just over the lower-right plant. After two linked cups and a downward curl there are two tall shafts, a ring, a crossing with a fine diagonal and a dark upper eye with a long descent. This is a different passage.'),
'The two isolated starts on f102v1',
('182-1','f102v1 · F234',182101001,182101006,'A fine down-left tail leaves the first ring, unlike the neighbour. The two shafts have a raised right eye. At the second foot there is a pointed turn before the next ring. It may belong to the foot. A narrow waist separates two lobes, then a short pocket has a right tail.'),
('182-1','f102v1 · near F235',182102001,182102006,'No clear tail on the first ring. The open cup touches the next ring. The upper lobe beyond it is dark and the last descent faint. This could belong to the swelling at the right.'),
('182-2','f102v1 · row 1',182001030,182001036,'A fine triangular head links to a ring, with a much longer downward stroke than the label’s diagonal. The raised right return of the two shafts appears open. One cup precedes a closed ring, two lobes and the descending pocket.'),
('182-3','f102v1 · row 10',182010021,182010027,'The darker triangle joins the small ring. A right loop closes over the pair of shafts. A single cup, ring, double lobe and pocket with a faint right descent follow. This is below the other tier.'),
('182-3','f102v1 · row 11',182011012,182011017,'No preceding triangle in this indexed group. Both shafts stand over a sharply bent foot, after which a low turn meets the ring. The lower curl ends beside a pale diagonal descending from the right.'),
('182-4','f102v1 · row 12',182012031,182012036,'A round opening with no preceding triangle. The shallow cup between two shafts and ring is pale. The last double loop and pocket stand close.'),
('119-1','f66r',119005009,119005022,'Adjacent copies each have a triangle with a downward stem and right link, a ring, paired shafts, one intervening cup and another enclosure, two lobes and a final pocket. The first cup and ring are considerably fainter. The two indexed groups are 25 px apart by their boxes.'),
'Other local matches and a counterexample',
('175-1','f99r · F070',175104001,175104003,'The ring and two shafts stand between the red and pale crowns. A short left tip rises freely. The last pocket has a thin descending edge.'),
('175-2','f99r · F084',175120001,175120003,'Beside the thin neck the low ring and pair of shafts are clear. A dark turn at the left of the tall pair does not settle whether a loop closes. The end curves down.'),
('175-2','f99r · row 5',175005010,175005013,'Both short labels would claim this one place. A triangle extends to the ring. The pair of tall strokes has a fine left tip, then a descending pocket.'),
('179-1','f101v · F177',179104001,179104004,'A low ring, paired shafts with a loop on the right, a second ring and a narrow crossed loop with a diagonal tail. A root above and the green blade on the right compete with the spiral below.'),
('179-2','f101v · row 2',179002032,179002036,'The triangle is much paler than the ring. Both shafts are visible before the second ring and the fine down-left tail. The text fades near the right fold.'),
('162-2','f89r1 · F023',162202001,162202004,'An isolated head with a fine descent precedes two shafts directly. A ring and a narrow loop with a crossing tail follow. This is the one G1 start among the clear eligible labels.'),
('139-1','f77r',139017008,139017024,'Two low bars each have a raised mark and one additional cup before a double lobe and pocket. Both are followed by a triangle and ring. After the next pair of shafts the first group ends with a ring and crossing, the second with a low arch, two free slants and a bowl. The available space varies.')]
start="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The triangle before a label</title>
<link rel="stylesheet" href="../../font/forms.css"><style>
body{margin:2rem auto 6rem;padding:0 1rem;max-width:56rem;color:#282520;background:#f9f8f2;font:17px/1.53 Georgia,serif}
h1,h2{line-height:1.13}h2{margin-top:3rem}h3,.meta,.codes{font:15px/1.4 system-ui,sans-serif}
article{padding:1rem 0;border-top:1px solid #ccc9bd}p{max-width:75ch}a{color:#195843}.forms{font:42px/1.5 "MS 408 Forms";margin:.4rem 0;overflow:auto;white-space:pre}
.meta,.codes{color:#59594d}.detail{display:block;max-width:100%;width:fit-content;overflow:auto}
</style><main><h1>The triangle before a label</h1>
<p>Choose a photograph to inspect the surrounding lines and drawings. The type follows the book’s assignments. Spaces follow indexed groups, and G13 is expanded. The short notes describe the photograph. These are selected checks, with no translation established.</p>"""
(HERE/'index.html').write_text(start+''.join(('<h2>'+item+'</h2>') if isinstance(item,str) else show(*item) for item in entries)+'</main></html>\n')
