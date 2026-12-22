"""Build the file:// photo comparison. Requires libvips and the ordinary Yale TIFFs."""
from pathlib import Path
import csv
from html import escape
import subprocess
import tempfile

D = Path(__file__).resolve().parent
ROOT = D.parent.parent
C = D / 'photos'
C.mkdir(exist_ok=True)


def rows(path, sep='\t'):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=sep)


scans = {int(r['order']): r for r in rows(ROOT/'index.csv', ',')}
keys = {r['code']: r['symbol'] for r in rows(D.parent/'parallel/groups.tsv')}
hits = list(rows(D/'witnesses.tsv'))
parts = {}
for r in rows(D.parent/'dictionary/10-review/visual/symbols/current/locations.tsv'):
    parts[int(r['scan']),int(r['ink'])] = r['panels'].split()[0]


def v(*args):
    subprocess.run(['vips', *map(str,args)], check=True)


def source(n, ink):
    r = scans[n]
    panel = int(parts[n,int(ink)].split(',')[0])
    return (f'<a href="../parallel/index.html#{n}/{panel}/{ink}">Ink {ink}</a> · '
            f'<a href="../../{r["file"]}">TIFF</a> · '
            f'<a href="{r["yale_original_url"]}">Yale</a>')


def signs(codes):
    run = ''.join(keys[c] for c in codes.split())
    return f'<span class="forms" aria-hidden="true">{run}</span><span>{codes}</span>'


def photo(name, title, n, start, x,y,w,h, turn=False):
    f = ROOT / scans[n]['file']
    out = C / (name+'.png')
    if turn:
        with tempfile.TemporaryDirectory() as t:
            tmp,rot = Path(t)/'tmp.v',Path(t)/'rot.v'
            v('crop',f,tmp,x,y,w,h)
            v('similarity',tmp,rot,'--angle',120)
            v('crop',rot,out,250,300,450,250)
    else:
        v('crop',f,out,x,y,w,h)
    alt = title+' · scan '+str(n)
    return (f'<figure><a href="photos/{name}.png"><img src="photos/{name}.png" alt="{alt}"></a>'
            f'<figcaption><b>{title}</b><span>{source(n,start)}</span></figcaption></figure>')


def grid(items=hits, extended=False):
    cards = []
    for r in items:
        n,ink = int(r['scan']), int(r['start'])
        gap = r['break_after_second' if extended else 'break_after_third']
        x,y,a,b = (int(r[k]) for k in ('x0','y0','x1','y1'))
        midx,midy = (x+a)//2,(y+b)//2
        w,h = (450,270) if extended else (360,240)
        left = min(max(midx-w//2,0),int(scans[n]['width'])-w)
        top = min(max(midy-h//2,0),int(scans[n]['height'])-h)
        path = 'photos/'+str(ink)+'.png'
        v('crop',ROOT/scans[n]['file'],D/path,left,top,w,h)
        angle = r['angle']
        tag = f' · {angle}°' if angle!='0' else ''
        lab = 'No break' if gap=='none' else gap.capitalize()
        name = {180004006:'f101v',180019039:'f102r1'}.get(ink, r["folio"].split(" (")[0])
        cards.append(f'''<article data-gap="{gap}">
<h4>{escape(name)} <small>{lab}{tag}</small></h4>
<a href="{path}" class="window"><img loading="lazy" src="{path}" width="{w}" height="{h}" alt="Scan {n}, ink {ink}"><i style="left:{(x-left)*100/w:.2f}%;top:{(y-top)*100/h:.2f}%;width:{(a-x)*100/w:.2f}%;height:{(b-y)*100/h:.2f}%"></i></a>
<div>{source(n, ink)}</div></article>''')
    return '\n'.join(cards)


specs = [
    ('edge','f102r1 · Below drawing 204',180,180115001,4490,2980,750,425),
    ('page','f103r · Line 53',183,183053041,1757,2948,750,425),
    ('layout','f102r1 · Vessel 38 and the two plants',180,180023001,2760,1720,2550,1710),
    ('herb','f1v · Left of the stalk',4,909,1100,2395,450,250),
    ('middle','f102r1 · Above the green leaf',180,180019041,4670,1890,450,250),
    ('other','f101v · Below the roots',180,180004008,590,2510,450,250),
    ('double','f68v2 · Second line, above the diagram',124,124023024,4680,390,760,300),
    ('label','f75v · Eighth compartment',136,136037001,1710,1430,360,220),
    ('second','f75v · Third compartment',136,136027001,900,1325,360,220),
    ('wide','f94r · Sixth line',169,169006023,1315,700,360,220),
    ('leaf','f102v2.27 · Below the green shape',181,181119001,1425,1985,450,250),
    ('arch','f48v.3 · Beyond the drawing',96,96005001,1903,448,450,250),
    ('tub','f70v2.30 · Turned 120° clockwise',127,127061001,980,1690,700,780,True),
    ('dab','f75v.3 · Second running line',136,136002012,905,350,450,250),
    ('above','f80r.2 · Above the head',145,145102001,140,38,450,250),
    ('bar','f76r.11 · The low bridge',137,137008024,1040,635,450,250),
]
data = {s[0]:photo(*s) for s in specs}
extended = list(rows(D/'extended.tsv'))
data.update(short=signs('G4 G296 G75'), long=signs('G64 G57 G54 G64 G75'), cards=grid(),
            flank=signs('G87 G54 G4 G296 G75'), more=grid(extended,True))
page = (D/'template.html').read_text()
for name, markup in data.items():
    assert '@'+name+'@' in page, name
    page = page.replace('@'+name+'@',markup)
(D/'index.html').write_text(page)
print(len(specs), 'plates and', len(hits)+len(extended), 'concordance images')

