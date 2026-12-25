"""Publish the photographic comparison and check both layers of the reading."""
from argparse import ArgumentParser
import html
import struct
from prepare import here, read


def frame(site, loc, emphasis):
    n = site['id']
    src = f"windows/{n}.png"
    width, height = struct.unpack('>II',(here/src).read_bytes()[16:24])
    x0,y0 = int(loc['left_origin']),int(loc['top_origin'])
    x,y,u,v = (int(loc[i]) for i in ('x1','y1','x2','y2'))
    l,t,r,b = map(int,site['fourth_box'].split())
    ink = loc['ink'].split()
    ids = f"{ink[0]}–{ink[-1]}"
    panel = html.escape(site['panel'])
    text = {'same':'Same five outlines','different':'Different outlines','open':'Reading open'}[site['full']]
    badge = {'source':'Vessel passage','comparison':'Proposed plant passage','control':'Comparison control'}.get(site['use'],text)
    tip = {'G3a':'Free left tip','G3b':'Left loop','G3u':'Unclear tip'}[site['tip']]
    edge = 'Both edges supported' if site['both_edges']=='1' else 'Contact with drawing' if n=='32' else 'Check outer spaces'
    caption = {'32':'The fourth sign encloses a pale centre. Its lower right edge has a slight nick.',
               '03':'Look for a short leg below the point where the pocket closes on the right.',
               '23':'The rim curves back into its base. Compare the small point on f99v.'}.get(n,'')
    caption = f'<p class="note">{caption}</p>' if emphasis else ''
    views=[]
    for mode,cx,cy,span,m1,m2 in [('group',(x+u)/2,(y+v)/2,260,x,u),
                                  ('detail',(l+r)/2,(b+t)/2,92,l,r),
                                  ('context',x0+width/2,y0+height/2,width,x,u)]:
        a=(cx-x0)/width*100
        d=(cy-y0)/height*100
        offset=50+(m1-cx)/span*100
        length=(m2-m1)/span*100
        views.append(f'<span class="view {mode}" style="--dx:{a:.4f}%;--dy:{d:.4f}%;--size:{width/span*100:.3f}%;--guide:{offset:.2f}%;--length:{length:.2f}%"><img src="{src}" alt="{panel} · ink {ids}"></span>')
    notes=[]
    for i in ['1','2']:
        file = site['reader'+i]
        reader = next(record for record in read(here/file) if record['id']==n)
        notes.append(f'<p><a href="{file}">Reader {i}</a> · {html.escape(reader["observation"])}</p>')
    return f"""<article id="w{n}">
<header><span>{badge}</span><b>{n}</b></header>
<h3>{panel} <small>line {loc['segment']}</small></h3>
<a class="plate" href="{src}" aria-label="Full window {n}">{''.join(views)}</a>
{caption}
<p class="spec">{tip} · {edge}</p>
<p class="meta">Ink {ids}<br>Fourth position {site['fourth_ink']}<br>x {x}–{u} &nbsp; y {y}–{v} &nbsp; · &nbsp; <a href="{loc['url']}">Yale {loc['scan']}</a></p>
<details><summary>Compare reader notes</summary>{''.join(notes)}</details>
</article>"""


def render():
    scores = {s['id']:s for s in read(here/'scores.tsv')}
    locations = {s['id']:s for s in read(here/'locations.tsv')}
    assert set(scores)==set(locations)
    start=['32','03','23']
    groups=[('Look at the fourth position',start),
            ('Other matches under the indexed divisions',[n for n,s in scores.items() if s['full']=='same' and n not in start and s['use']=='other']),
            ('Open comparisons',[n for n,s in scores.items() if s['full']=='open' and s['use']=='other']),
            ('A difference in at least one position',[n for n,s in scores.items() if s['full']=='different' and s['use']=='other']),
            ('Controls for the left tip',[n for n,s in scores.items() if s['use']=='control'])]
    assert sorted(n for _,ids in groups for n in ids)==sorted(scores)
    sections=[]
    for j,(label,ids) in enumerate(groups):
        block='\n'.join(frame(scores[n],locations[n],j==0) for n in ids)
        sections.append(f'<section><h2>{label}</h2><div class="grid">{block}</div></section>')
    return (here/'viewer.template').read_text().replace('<!-- photographs -->','\n'.join(sections))


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    page=here/'index.html'
    content=render()
    if p.parse_args().check:
        assert page.read_text()==content
    else:
        page.write_text(content)
