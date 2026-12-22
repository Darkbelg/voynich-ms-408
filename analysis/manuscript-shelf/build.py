"""Build the shelf locally, without server requests. Run prepare.py first."""
import csv, json, hashlib, re
from html import escape as h
from datetime import datetime, timezone
from itertools import groupby
from functools import lru_cache
from xml.etree import ElementTree as ET
from PIL import Image
from markdown_it import MarkdownIt
from acquire import D, ORIG
from records import pdfs, oxford, record
from wellcome import wellcome, width, manifest
from collection import london, archive_ids
from scans import canvases
from prepare import thumb, image

def read(name,delimiter='\t'):
    with (D/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter=delimiter))
def table(name,rows):
    with (D/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
books=read('catalogue.tsv')
scans=read('../../index.csv',',')
logs={x['local']:x for x in map(json.loads,(D/'acquisition.jsonl').read_text().splitlines())}
def local(path):
    return str(path.relative_to(D))
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def owner(book):
    if book=='wellcome' or (ORIG/book/'catalogue.json').is_file():return 'Wellcome Collection, London'
    if book in oxford:return 'Bodleian Libraries, University of Oxford'
    if book=='sloane4016':return 'British Library'
    if book.startswith('cpp_'):return 'Historical Medical Library of The College of Physicians of Philadelphia'
    if book=='openn':return 'OPenn, University of Pennsylvania Libraries / Internet Archive'
    return 'University of Pennsylvania Libraries, Kislak Center'
def notice(b):
    if b in wellcome:return 'Public Domain Mark · Wellcome Collection'
    if b in oxford:
        return 'Photo © Bodleian Libraries, University of Oxford · CC BY-NC 4.0 · thumbnails reduced'
    if b=='sloane4016':
        return 'Digitised by the British Library with support from M. Moleiro. The library states “Public Domain in most countries other than the UK.”'
    return 'Public domain mark · facsimile via Internet Archive'
@lru_cache
def version(book):
    if book=='wellcome':return 'Wellcome catalogue v2 · search snapshot'
    if book in wellcome:return 'Wellcome work '+book+' · IIIF Presentation 2 · '+manifest(book).split('/')[-1]
    if (ORIG/book/'catalogue.json').is_file():return 'Wellcome catalogue v2 · work '+book
    if book=='openn':return 'Catalogue snapshot'
    if book=='sloane4016':return 'IIIF Presentation 3 · vdc_100165172997.0x000001'
    if book in oxford:
        m=json.loads((ORIG/book/'manifest.json').read_text())
        return 'IIIF Presentation 2 · record created '+next(x['value'] for x in m['metadata'] if x['label']=='Record Created')
    m=json.loads((ORIG/book/'ia.json').read_text())
    f=next((x for x in m['files'] if x['name']==book+'.pdf'),{})
    if 'mtime' in f:return 'Archive PDF dated '+datetime.fromtimestamp(int(f['mtime']),timezone.utc).isoformat()
    return 'Archive item '+book
def sources():
    rows=[]
    for rel,log in sorted(logs.items()):
        book=rel.split('/')[0]
        path=ORIG/rel
        assert path.stat().st_size==log['bytes'] and sha(path)==log['sha256'],rel
        rows.append(dict(local=local(path),institution=owner(book),retrieved_utc=log['date'],version=version(book),
                         original_url=log['url'],resolved_url=log['response'].split()[-1],bytes=log['bytes'],sha256=log['sha256']))
    assert {local(p) for p in ORIG.glob('*/*') if p.is_file() and p.suffix!='.part'}=={r['local'] for r in rows}
    table('sources.tsv',rows)
def labels(book,n):
    names={i:f'PDF p. {i}' for i in range(1,n+1)}
    tei=ORIG/book/'record.xml'
    if tei.exists():
        surfaces=ET.parse(tei).findall('.//{*}surface')
        assert len(surfaces)==n
        for i,surface in enumerate(surfaces,1):
            web=next(g for g in surface if g.get('url','').startswith('web/'))
            with Image.open(image(book,i)) as img:
                assert img.size==tuple(int(web.get(k).removesuffix('px')) for k in ('width','height'))
            names[i]+=' · '+surface.get('n')
    return names
def views(row):
    b=row['id']
    n=int(row['views'])
    if b in pdfs:
        src=ORIG/b/(b+'.pdf')
        url=logs[str(src.relative_to(ORIG))]['url']
        listing=[(i,name,url+f'#page={i}') for i,name in labels(b,n).items()]
    else:
        listing=list(canvases(b))
        assert len(listing)==n
    for i,label,url in listing:
        path=image(b,i)
        if b in pdfs:
            loc=local(src)+f'#page={i}'
        else:
            loc=local(path)
            given=logs[str(path.relative_to(ORIG))]['url']
            if b in oxford or b in wellcome:
                url+=f'/full/{width if b in wellcome else 1200},/0/default.jpg'
            assert given==url
            url=given
        yield dict(id=b,shelfmark=row['shelfmark'],view=i,label=label,original=loc,source_url=url,image=local(path),
                   thumb=local(thumb(b,i)),image_sha256=sha(path),thumb_sha256=sha(thumb(b,i)))
def head(title,prefix=''):
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} · MS 408</title><link rel="stylesheet" href="{prefix}shelf.css">
<body>'''
def yale_options():
    return ''.join(f'<option data-url="{h(x["yale_original_url"])}">{x["order"]} · {h(x["yale_label"])}</option>' for x in scans)
def grid_link(x):
    pdf=f' data-pdf="../{x["original"]}"' if x['id'] in pdfs else ''
    return f'''<a href="../{x["image"]}" data-source="{h(x["source_url"])}"{pdf}><img src="../{x["thumb"]}" loading="lazy" alt=""><span>{x["view"]} · {h(x["label"])}</span></a>'''
def reader(row,items):
    b=row['id']
    title=row['title']
    options=''.join(f'<option>{i["view"]} · {h(i["label"])}</option>' for i in items)
    grid='\n'.join(map(grid_link,items))
    metadata='ia.json' if b in pdfs else 'manifest.json'
    extra=''
    if b in wellcome:
        extra=f' <a href="../originals/{b}/catalogue.json">Local description</a>'
    if (ORIG/b/'record.xml').exists():
        extra+=f' <a href="../originals/{b}/record.xml">Folio map</a>'
    return head(title,'../')+f'''
<header class="bar"><a href="../index.html">← Shelf</a><strong>{h(row["shelfmark"])} &nbsp; / &nbsp; {h(title)}</strong>
<button id="mode" hidden>All views</button>
<a href="{record(b)}" target="_blank" rel="noopener">Institutional record ↗</a></header>
<main>
<section id="intro"><h1>{h(title)}</h1><p>{h(row["origin"])} · {row["views"]} views</p><p>{h(row["note"])}</p></section>
<div id="toolbar" hidden>
<button id="prev" aria-label="Previous view">←</button>
<label>View <input type="number" id="position" min="1" max="{len(items)}" required></label>
<span>of {len(items)}</span><button id="next" aria-label="Next view">→</button>
<select id="page" aria-label="Choose page or folio">{options}</select>
<label>Compare <select id="yale"><option>Choose MS 408 scan</option>{yale_options()}</select></label>
<a id="cite"></a>
</div>
<section id="reader" hidden>
<figure><a id="full" target="_blank" rel="noopener"><img id="scan" alt=""></a>
<figcaption><span id="label" aria-live="polite"></span> · <a id="source" target="_blank" rel="noopener">Original online ↗</a></figcaption></figure>
<figure id="yale-view" hidden><a id="other-full" target="_blank" rel="noopener"><img id="other" alt=""></a>
<figcaption><span id="other-label"></span> · <a id="visual">Visual book</a> · <a id="yale-source">Yale ↗</a></figcaption></figure>
</section>
<nav id="grid" aria-label="All manuscript views">{grid}</nav>
</main>
<footer><span>{h(owner(b))} · {h(notice(b))}</span> <a href="../originals/{b}/{metadata}">Local record</a>{extra}
<p>{h(row["note"])}</p>
Click a photograph for full size. Use ← and → to turn pages. The Yale image stays in place.</footer>
<script src="../reader.js"></script></body></html>'''
def passages(row):
    b=row['id']
    if not row['folios']:return ''
    lookup={label:i for i,label,_ in canvases(b) if label!='-'} if b in wellcome else {}
    links=[]
    for label in row['folios'].split():
        if b in pdfs:
            n=int(label)
            unit='PDF p.'
        else:
            n=lookup[label]
            unit='p.' if label.isdecimal() else 'f.'
        assert 1<=n<=int(row['views'])
        links.append(f'<a href="books/{b}.html#{n}">{unit} {h(label)}</a>')
    return '<nav class="links" aria-label="Selected folios">' + ''.join(links) + '</nav>'
def keywords(b):
    terms=[b,owner(b)]
    if b in pdfs:
        meta=json.loads((ORIG/b/'ia.json').read_text())['metadata']
        code=meta.get('language','')
        names={'heb':'Hebrew','per':'Persian','lat':'Latin','ger':'German','gmh':'German','eng':'English',
               'frm':'French','arm':'Armenian','ita':'Italian','fre':'French','enm':'English'}
        terms += [str(meta.get('title',''))]+[names.get(k,k) for k in (code if isinstance(code,list) else [code])]
    elif b in wellcome:
        meta=json.loads((ORIG/b/'catalogue.json').read_text())
        terms += [meta['title']]+[x['label'] for x in meta.get('languages',[])]
    elif b in oxford:
        meta=json.loads((ORIG/b/'manifest.json').read_text())
        terms += [x['value'] for x in meta['metadata'] if x['label']=='Language']
    return h(' '.join(terms))
def card(row):
    b=row['id']
    opening=row['opening']
    base=f'books/{b}.html'
    link=f'<a href="originals/{b}/{b}.pdf">PDF</a>' if b in pdfs else f'<a href="originals/{b}/manifest.json">Manifest</a>'
    return f'''<article data-find="{keywords(b)}">
<a class="cover" href="{base}#{opening}"><img src="{local(thumb(b,int(opening)))}" alt="">
<div><small>{h(row["shelfmark"])} · {row["views"]} views</small><h3>{h(row["title"])}</h3>
<span>{h(row["origin"])}</span></div></a>
<p>{h(row["note"])}</p>{passages(row)}<div class="links"><a href="{base}#grid">All views</a>{link}<a href="{record(b)}">Source ↗</a></div>
</article>'''
new_ids=set(archive_ids+london)
additions=[b for b in books if b['added']=='2026-12-22' and b['id'] not in new_ids]
latest=[b for b in books if b['id'] in new_ids]
notes={'544':'Garlic and leek in three lists','simples':'Two names change places','tables':'Medicine under the Moon','5650':'Where the women’s treatises begin'}
note_titles={**notes,'544-reader':'MS.544 · Independent reading'}
def note_html(name):
    source=(D/'notes'/f'{name}.md').read_text()
    body=MarkdownIt().enable('table').render(source)
    return head(note_titles[name],'../')+f'''
<header class="bar"><strong>Reading notes</strong><a href="../latest.html">← Latest manuscripts</a>
<a href="../index.html">Full shelf</a><a href="../sources.tsv">Sources</a></header>
<main class="home note">{body}</main></body></html>'''
def index(selection=books):
    total=sum(int(b['views']) for b in selection)
    title='Plants, remedies and the stars'
    examples='<a href="books/sloane4016.html#45/7">Sloane f. 18r with MS 408 f3r</a><a href="books/ljs419.html#41/175">Erbario with MS 408 f99r</a>'
    if selection is latest:
        title='More manuscripts for comparison'
        examples=('<a href="books/jcufy2hj.html#84/7">Illustrated herbal with f3r</a>'
                  '<a href="books/b9eu52aw.html#261/175">Herbs and diseases with f99r</a>'
                  '<a href="books/tuagebxw.html#83/146">Women’s medicine with f80v</a>'
                  '<a href="books/xd2wdmj3.html#12/121">Lunar diagram with f67r</a>'
                  '<a href="books/ljs443.html#425/124">Armenian spiral with f68v</a>'
                  '</nav><nav class="paths"><b>Reading notes</b>'+
                  ''.join(f'<a href="notes/{name}.html">{h(title)}</a>' for name,title in notes.items()))
    elif selection is additions:
        title='First additions · 22 December 2026'
        examples='<a href="books/mejce2xx.html#101/7">MS.574 f. 47r with MS 408 f3r</a><a href="books/ljs226.html#9/129">Zodiac calendar with f71r</a>'
    switch=''.join(f'<a href="{url}">{label}</a>' for url,label,items in (
        ('index.html','Full shelf',books),('latest.html',f'{len(latest)} latest manuscripts',latest),
        ('additions.html',f'Previous {len(additions)} additions',additions)) if selection is not items)
    content=''.join(f'<h2 id="s{i}">{h(name)}</h2><section class="cards">'+
                    '\n'.join(map(card,group))+'</section>' for i,(name,group) in enumerate(groupby(selection,lambda b:b['section']),1))
    return head(title)+f'''
<header class="bar"><strong>Beinecke MS 408</strong><a href="../herbal-index/index.html">Herbal comparisons</a>
<a href="../parallel/index.html">Visual book</a><a href="sources.tsv">Sources</a><a href="views.tsv">Page register</a></header>
<main class="home"><small>Offline collection · {len(selection)} shelfmarks · {total:,} views</small>
<h1>{title}</h1>
<p class="lead">Choose a manuscript to open a sample page. Select <b>All views</b> to see every image in order, or place a Yale scan beside the page.</p>
<nav class="paths">{switch}<a href="#s1">Plants ↓</a><a href="#s2">Remedies ↓</a><a href="#s3">Medicine and astrology ↓</a><a href="#s4">Women’s medicine ↓</a></nav>
<nav class="paths">{examples}</nav>
<div class="search"><label for="find">Find a manuscript</label><input id="find" type="search" placeholder="Shelfmark, title or keyword"><output id="count" for="find"></output></div>
{content}
</main><footer>All published views in the selected files are included. {'' if selection is not books else 'One item is a single leaf. Oxford’s Canon. Misc. 408 is a set of slides.'}
<script src="filter.js"></script>Page references in PDFs count all views, including covers. An arrow ↗ marks an external source. <a href="README.md">Coverage and credits</a></footer>
</body></html>'''
if __name__=='__main__':
    assert len(scans)==213 and len(set(b['id'] for b in books))==len(books)
    sources()
    (D/'books').mkdir(exist_ok=True)
    all_views=[]
    for row in books:
        items=list(views(row))
        all_views.extend(items)
        (D/'books'/(row['id']+'.html')).write_text(reader(row,items))
    table('views.tsv',all_views)
    (D/'index.html').write_text(index())
    (D/'additions.html').write_text(index(additions))
    assert {b['id'] for b in latest}==new_ids
    (D/'latest.html').write_text(index(latest))
    for name in note_titles:
        (D/'notes'/f'{name}.html').write_text(note_html(name))
    print(len(books),'shelfmarks,',len(all_views),'views,',len(logs),'original files')
