"""Reproduce the two photographic keys with libvips, without changing the ink."""
from pathlib import Path
import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
with (HERE.parents[1] / 'corpus/sources.csv').open() as f:
    sources = {int(r['order']): r for r in csv.DictReader(f)}


def vips(*args):
    run(['vips', *map(str, args)], check=True)


def sheet(records, dst, across=4, width=208, height=184, zoom=3):
    with TemporaryDirectory() as work:
        def panel(pair):
            i, row = pair
            p = Path(work) / str(i)
            p.mkdir()
            scan, l, t, r, b = [int(row[k]) for k in ('scan','left','top','right','bottom')]
            source = sources[scan]
            factor = min(zoom, (width-12)/(r-l), (height-8)/(b-t))
            w, h = round(width/factor), round(height/factor)
            x = max(0, min((l+r-w)//2, int(source['width'])-w))
            y = max(0, min((t+b-h)//2, int(source['height'])-h))
            vips('crop', ROOT/source['file'], p/'raw.v', x, y, w, h)
            vips('resize', p/'raw.v', p/'zoom.v', width/w, '--vscale', height/h)
            a, z = (l-x)*width/w, (r-x)*width/w
            (p/'text.svg').write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="33">
<rect width="100%" height="100%" fill="#f8f6f0"/>
<g font-family="DejaVu Sans" fill="#203f36" font-size="15">
<text x="6" y="21" font-weight="bold">{row['code']}</text>
<text x="{width-6}" y="21" text-anchor="end">{row['ink']}</text>
<path d="M {a} 31 H {z}" stroke="#aa4410" stroke-width="4"/></g></svg>""")
            vips('flatten', p/'text.svg', p/'title.v')
            vips('join', p/'title.v', p/'zoom.v', p/'panel.v', 'vertical')
            return p/'panel.v'
        with ThreadPoolExecutor(5) as pool:
            panels = list(pool.map(panel, enumerate(records)))
        vips('arrayjoin',' '.join(map(str, panels)),dst,'--across',across,'--shim',6,
             '--background','231 229 221')


def head_examples():
    with (HERE/'../g3/examples.tsv').open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def guide(rows):
    from html import escape
    with (HERE/'definitions.tsv').open() as f:
        definitions = list(csv.DictReader(f, delimiter='\t'))
    tips = json.loads((HERE/'../g3/forms.json').read_text())
    # Keep a tip modifier with its base so the font can shape the pair.
    symbols = re.compile('[' + re.escape(''.join(d['symbol'] for d in definitions) + '◬') + '][₁₂]?')
    def labelled(text):
        return symbols.sub(r'<i aria-hidden="true">\g<0></i>', escape(text))

    menu, sections = [], []
    for d in definitions:
        code = d['code']
        name = labelled(f"{code} {d['symbol']}")
        menu.append(f'<a href="#{code}">{name}</a>')
        cards = []
        if code=='G3':
            for j,r in enumerate(head_examples()):
                tip = labelled(' '.join(tips[r['code']]))
                title = f"f115r · Ink {r['ink']} · "+' '.join(r[k] for k in ('left','top','right','bottom'))
                cards.append(f'''<a href="g3.png" id="{r['code']}" title="{title}"><b>{tip}</b><span role="img" aria-label="{title}" style="background-image:url(g3.png);background-position:-{214*j}px 0"></span></a>''')
            cards.append('<p style="width:100%">Compare the two lines on f115r above. The older examples below include a faint left return on f114v.</p>')
        for plate in ('key','variants'):
            for j, r in enumerate(x for x in rows if x['plate']==plate):
                if r['code'].strip('[]ab') != code:
                    continue
                x, y = 214*(j%4), 223*(j//4)
                src = sources[int(r['scan'])]
                box = ' '.join(r[k] for k in ('left','top','right','bottom'))
                title = f"{src['yale_label']} · {r['code']} · Ink {r['ink']} · {box}"
                cards.append(f'<a href="{plate}.png" title="{title}"><span role="img" aria-label="{title}" style="background-image:url({plate}.png);background-position:-{x}px -{y}px"></span></a>')
        assert cards, code
        if code=='G7':
            comparison = labelled('Compare G7a △ and G7b ◬ in the manuscript')
            cards.append(f'<p><a href="../g7/index.html">{comparison}</a>. Follow the right arm out and back. A long left curl alone leaves the right arm compact. Keep intermediate spans, unclear ink and challenged identifications separate.</p>')
        sections.append(f'''<article id="{code}"><h2>{name}</h2><section>
<p>{labelled(d['outline'])}</p><p>{labelled(d['check'])}</p>
<div>{''.join(cards)}</div></section></article>''')
    html = '''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MS 408 · Illustrated sign guide</title>
<link rel="stylesheet" href="../../../../font/forms.css">
<style>
*{box-sizing:border-box}body{max-width:1060px;margin:auto;padding:2rem 1rem 5rem;background:#f8f6f0;color:#1c342d;font:17px/1.5 "MS 408 Forms",system-ui,sans-serif}
h1,h2{font:normal 2.3rem "MS 408 Forms",Georgia,serif;margin:0}h2{font-size:1.75rem}p{margin:0 0 .6rem;max-width:78ch}
a{color:#18594d;text-underline-offset:3px}nav,div{display:flex;flex-wrap:wrap;gap:.45rem}
i{font:normal 1.8rem/1 "MS 408 Forms";vertical-align:-.1em}h2 i{font-size:2.6rem}
nav a{border:1px solid #c3cdc7;padding:.35rem .65rem .5rem;text-decoration:none;border-radius:4px}
a:hover,a:focus{outline:2px solid #a34a24}article{display:grid;grid-template-columns:8rem 1fr;padding:1.6rem 0;border-top:1px solid #bdcbc3;scroll-margin:1rem}
article:target h2{color:#a04019}span{display:block;width:208px;height:217px}nav{margin:1rem 0 2rem}section p+p{color:#52605a}
@media(max-width:680px){article{display:block}h2{margin-bottom:.5rem}div{gap:.15rem}}
</style>
<h1>Illustrated sign guide</h1>
<p>MS 408 · Yale colour photographs · <a href="key.png">Full key</a> · <a href="variants.png">Variants</a> · <a href="examples.tsv">Coordinates</a></p>
<p>Describe the ink in its line first. Then compare the junctions and count independent strokes. The orange line marks the width of the example. Magnification varies. Select a detail for the full sheet. Brackets indicate a doubtful reading.</p>
<p>These are working groups of outlines. A connected form may have several parts. Neither letter counts nor readings follow from the labels.</p>
<nav>''' + ''.join(menu) + '</nav>\n' + '\n'.join(sections) + '''
<p>In 202001019 the foot is also indexed as 202001018. In 203036005 the tip appears closed, though a separate touching stroke could account for the closure.</p>
</html>\n'''
    (HERE/'index.html').write_text(html)


if __name__ == '__main__':
    with (HERE/'examples.tsv').open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    for name in ('key','variants'):
        sheet([r for r in rows if r['plate']==name], HERE/(name+'.png'))
    sheet(head_examples(), HERE/'g3.png', across=2)
    guide(rows)
