"""Reproduce the ordinary Yale details and a local comparison page. Requires vips."""
import csv, subprocess, hashlib
from pathlib import Path
out=Path(__file__).resolve().parent
repo=out.parents[1]
cases=[
(20,2260,1760,485,455,'Blue and pale yellow','Three upper petals carry blue. The two below have a warm yellow wash.'),
(85,1510,1470,758,440,'Yellow ochre','The yellow centres repeat across the heads. The rays largely match the parchment.'),
(160,755,1240,340,270,'Unfilled head','The grey-green background continues across the head. No clear white fill or yellow centre.'),
(97,1782,558,340,260,'Brick red','The red ends at the junction with the dark blue.'),
(88,2000,930,540,435,'Salmon pink','Thin pinkish strokes run down both swollen heads. The space between them stays pale.'),
(105,1080,110,740,660,'Red stripes','Small red strokes beneath the rays give the heads a pink cast at page scale.'),
(24,1718,1278,340,260,'Orange-brown','The rust-coloured scales sit alongside green ones.'),
(176,1780,850,460,550,'Peach','The two swollen bases have different depths of peach wash.'),
(46,1382,2414,340,260,'Green and blue-green','The right blade is distinctly blue-green beside an olive and ochre area.'),
(4,1250,370,640,585,'Dark brown','A brown dome above a pale cup. Green and ochre alternate on the leaves.'),
(84,1930,230,340,260,'Dark centre','The centre of the star looks dark brown against the pale yellow points.'),
(99,806,1118,340,260,'Blue','The cups carry blue of varying intensity within their outlines.')]
index={int(r['order']):r for r in csv.DictReader((repo/'index.csv').open())}
(out/'details').mkdir(exist_ok=True)
page=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plant colours · MS 408</title><style>
body{max-width:1160px;margin:3vw auto;padding:0 4vw;background:#f9f7f1;color:#203a2b;font:16px/1.45 system-ui}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(315px,100%),1fr));gap:22px}
h1,h2{font:normal 40px Georgia,serif;margin:10px 0}h2{font-size:24px}a{color:inherit}img{background:#e8e4da;display:block;width:100%;height:265px;object-fit:contain}
small{display:block;margin:10px 0;font-size:13px}article{border-top:1px solid #bbb;padding-top:12px}
</style><h1>Plant colours in MS 408</h1><p>Ordinary Yale photographs · Select a detail to open it at original size. The colour descriptions refer to visible marks. Pigments and intended shades remain open.</p><main>''']
for n,x,y,w,h,title,note in cases:
    r=index[n]
    dest=f'details/{n:03}.png'
    src=repo/r['file']
    assert hashlib.sha256(src.read_bytes()).hexdigest()==r['sha256']
    subprocess.run(['vips','extract_area',str(src),str(out/dest),*map(str,[x,y,w,h])],check=True)
    page.append(f"""<article id="s{n}"><a href="{dest}"><img alt="{title} on f{r['yale_label']}" src="{dest}"></a>
<h2>{title}</h2>{note}
<small>f{r['yale_label']} · <a href="../../{r['file']}">Local TIFF</a> · <a href="{r['yale_original_url']}">Yale</a><br>x {x}–{x+w} · y {y}–{y+h}</small></article>""")
page.append('</main><p><a href="palette.md">Reading notes</a> · <a href="../../index.csv">Yale index and checksums</a></p></html>')
(out/'index.html').write_text('\n'.join(page))
