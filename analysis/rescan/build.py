"""Rebuild with Python 3.11+, Pillow and Poppler pdfimages. No network access."""
from pathlib import Path
import csv, hashlib, subprocess, tempfile, html, os, re, sys, json
from urllib.parse import quote,unquote
from PIL import Image
from pairs import items
here=Path(__file__).resolve().parent
os.chdir(here)
root=here.parents[1]
a=root/'analysis'
out=here/'views'
out.mkdir(exist_ok=True)
Image.MAX_IMAGE_PIXELS=150_000_000
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t' if p.suffix=='.tsv' else ',')
def relative(p):
    return os.path.relpath(p,here)
def href(p):
    return quote(relative(p),safe='/._-')
def esc(t):
    return html.escape(str(t),quote=True)
yale={r['order']:r for r in rows(root/'index.csv')}
dirs={
 'pal':'reproductive-tests/05-recipes/originals/pal/',
 'hd':'medieval-reference/cases/paired/originals/',
 'bel':'north-italy/astroherbs/originals/',
 'ma':'north-italy/herbals/originals/marciana/',
 'pa':'north-italy/herbals/originals/pavia/',
 'fl':'north-italy/herbals/originals/firenze/',
 'mo':'north-italy/us/originals/m873/m873.',
 'mi':'north-italy/us/originals/m355/m355.',
 'we':'north-italy/uk/originals/MS19/',
 'hl':'north-italy/origins/originals/h277/',
 'ast':'sky/aldebaran-medieval/latin/originals/BAV/',
 'an':'medieval-plant-calibration-independent/originals/m652_',
 'gh':'medieval-plant-calibration/monkshood/originals/',
 'fo':'language-history/fontana/originals/',
 'vi':'medieval-reference/cases/latin/originals/c',
 'ga':'reproductive-tests/02-illustrations/originals/g74.',
 'vit':'reproductive-tests/05-recipes/originals/vit/',
 'ca':'garda-languages/books/originals/carrara-',
 'bl':'garda-languages/books/originals/belluno-',
 'cu':'medieval-reference/cases/english/originals/p',
 'itn':'medieval-reference/cases/italian/originals/',
 'ba':'medieval-reference/cases/baths/originals/f',
 'ge':'medieval-reference/cases/german/originals/gallery',
 'alc':'canister-parallels/alchemy/originals/ms2-',
}
pdfs={'rom':'recipe-parallels/simples/originals/rome.pdf',
      'it':'medieval-reference/cases/italian/originals/b18763571.pdf',
      'sl':'voynich-ninja/vessels/originals/apothecary.pdf',
      'fr':'medieval-reference/cases/french/originals/MS626.pdf'}
def resolve(key):
    if key in yale: return root/yale[key]['file'],None
    code,n=key.split(':')
    if code in pdfs: return a/pdfs[code],n
    return a/(dirs[code]+n+'.jpg'),None
used=set(x[0] for *_,panels in items for x in panels)
sources={}
for key,r in yale.items():
    sources[root/r['file']]=(r['yale_original_url'],'Yale University Library, Beinecke MS 408','unknown, held by 2026-12-21',r['yale_label']+' · TIFF '+r['image_id'],r['sha256'])
registers=['north-italy/uk/MS19-images.tsv','north-italy/origins/images.tsv','sky/aldebaran-medieval/latin/register.csv','medieval-plant-calibration/monkshood/purdue.csv','north-italy/astroherbs/sources.tsv','medieval-reference/cases/paired/sources.tsv','figures/fertility/comparison/sources.csv']
registers += [f'{d}/sources.tsv' for d in ['north-italy/herbals','north-italy/us','canister-parallels/alchemy','recipe-parallels/simples','voynich-ninja/vessels','visualize-roots/names']+['medieval-reference/cases/'+d for d in ['italian','french','latin','baths','german','english']]]
registers += [f'{d}/sources.csv' for d in ['garda-languages/books','medieval-plant-calibration-independent','reproductive-tests/02-illustrations','reproductive-tests/05-recipes','language-history/fontana','bouchard-overlap']]
for name in registers:
    reg=a/name
    for r in rows(reg):
        def field(names):
            return next((r.get(k,'') for k in names.split() if r.get(k)),'')
        path=field('local_path path local file')
        if not path or path.startswith('..'):continue
        p=reg.parent/path
        author=field('institution author_institution author_or_institution institution_or_author provider creator author publisher')
        date=field('retrieved retrieved_utc retrieved_UTC retrieved_or_attempted_utc retrieval_date')
        ver=field('version version_or_scope version_or_id version_or_location reference commit shelfmark record')
        if name.endswith('purdue.csv'):
            author,date,ver='Purdue University, Herbal Images','2026-12-18',r['book']+' '+r['location']
        sources[p]=(field('url original_url original'),author,date,ver,field('sha256 sha256_or_error'))
extra={
 'green':('figures/fertility/comparison/originals/green.pdf','M. H. Green, The Trotula (2001) · §§208, 213, 216, pp. 150–153','#page=169'),
 'rue':('north-italy/us/originals/m873/152.html','Morgan M.873 f. 76v · middle plant, line 297',''),
 'cockayne':('reproductive-tests/05-recipes/originals/leechdomswortcun01cock_djvu.txt','Cockayne, Leechdoms I (1864) · IV, lines 12152–12157 and XI, lines 12812–12814',''),
 'berbena':('north-italy/us/originals/m873/037.html','Morgan catalogue · M.873 f. 19r, line 297',''),
 'garden':('visualize-roots/names/originals/proposals.html','The Voynich Garden · lines 7409–7421',''),
 'wagner':('north-italy/herbals/originals/wagner-study.pdf','Eva-Maria Wagner · appendix 2, p. 223, Clm 28531 f. 31v','#page=233'),
 'castor':('north-italy/us/originals/m873/147.html','Morgan catalogue · M.873 f. 74r, line 297',''),
 'waterlily':('north-italy/us/originals/m873/130.html','Morgan catalogue · M.873 f. 65v, line 297',''),
 'bouchard':('bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/BOTANIQUE.md','Bouchard · botanical sequence test',''),
 'astro':('bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/ASTRES.md','Bouchard · zodiac comparisons',''),
 'shop':('voynich-ninja/vessels/originals/sloane.html','British Library · Sloane 1977, lines 448 and 523','')}
checked=set()
def check(p):
    if p in checked:return
    url,author,date,version,digest=sources[p]
    assert all([url,author,date,version,digest]),(p,sources[p])
    with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest,(p,digest)
    checked.add(p)
def verify_inputs():
    for k in sorted(used):
        path,page=resolve(k)
        assert path in sources,(k,path)
        check(path)
    for path,_,_ in extra.values():check(a/path)
    assert len(set(it[1] for it in items))==len(items)
verify_inputs()
def save(im,filename,size):
    if not filename.exists() or '--refresh' in sys.argv:
        im=im.convert('RGB')
        im.thumbnail(size,Image.Resampling.LANCZOS)
        im.save(filename,quality=91,subsampling=0)
def png_or_jpg(p,page,tmp):
    if not page:return p
    pref=tmp/(p.stem+'-'+page)
    f=tmp/(pref.name+'-000.jpg')
    if not f.exists():
        subprocess.run(['pdfimages','-j','-f',page,'-l',page,str(p),str(pref)],check=True)
    return f
def link(p,page=None):
    suf='#page='+page if page else ''
    return f'<a href="{href(p)+suf}">Local original</a> · <a href="{esc(sources[p][0]+suf)}">Source</a>'
manifest=[]
def panel(key,label,box,anchor,n,tmp):
    path,page=resolve(key)
    raw=png_or_jpg(path,page,tmp)
    stem=key.replace(':','-')
    large=out/(stem+'.jpg')
    with Image.open(raw) as im:
        w,h=im.size
        save(im,large,(2200,2200))
        if box:
            x,y,r,b=box
            assert 0<=x<r<=w and 0<=y<b<=h,(key,box,im.size)
            detail=out/(anchor+'-'+str(n)+'.jpg')
            save(im.crop(box),detail,(1630,1630))
        else:
            box=(0,0,w,h)
            detail=large
    coords=', '.join(map(str,box))
    manifest.append([anchor,label,relative(path),page or '',w,h,*box,*sources[path]])
    return f'''<figure><button class="open" data-full="{href(large)}" data-title="{esc(label)}" aria-label="Enlarge {esc(label)}"><img loading="lazy" src="{href(detail)}" alt="{esc(label)}"></button>
    <figcaption>{esc(label)}<small>{link(path,page)}</small><small class="box">{coords}</small></figcaption></figure>'''
def ref(tag):
    fn,label,frag=extra[tag]
    p=a/fn
    return f'<a href="{href(p)+frag}">{esc(label)}</a> (<a href="{esc(sources[p][0]+frag)}">online</a>)'
def write():
    sections=list(dict.fromkeys(r[0] for r in items))
    nav=''.join(f'<a href="#{next(x[1] for x in items if x[0]==s)}">{s}</a>' for s in sections)
    blocks=[]
    with tempfile.TemporaryDirectory() as d:
        for i,(category,id,title,text,notes,panels) in enumerate(items,1):
            credit=' · '.join(f'<a href="{s if "/" in s else "readers/"+s}.md">{s.split("/")[-1]}</a>' for s in notes)
            views=''.join(panel(k,t,b[0] if b else None,id,j,Path(d)) for j,(k,t,*b) in enumerate(panels,1))
            blocks.append(f'''<article id="{id}"><header><span>{i:02} / {len(items)} &nbsp; {category}</span><a href="#{id}">§</a></header>
<h2>{esc(title)}</h2><div class="spread n{len(panels)}">{views}</div><p>{esc(text)}</p><aside>Reader notes &nbsp; {credit}</aside></article>''')
    for f,label,frag in extra.values():manifest.append(['reference',label,relative(a/f),frag.split('=')[-1]]+['']*6+list(sources[a/f]))
    with (here/'sources.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t')
        w.writerow('comparison caption local_path pdf_page width height left top right bottom original_url institution retrieved version sha256'.split())
        w.writerows(manifest)
    notes=''.join(f'<li><a href="readers/{p.name}">{esc(p.read_text().splitlines()[0].lstrip("# "))}</a></li>' for p in sorted((here/'readers').glob('*.md')))
    s=(here/'template.html').read_text().replace('@nav',nav).replace('@count',str(len(items))).replace('@cards','\n'.join(blocks)).replace('@notes',notes)
    for tag in extra:s=s.replace('@'+tag,ref(tag))
    (here/'index.html').write_text(s)
    for path in re.findall(r'(?:src|href|data-full)="([^"]+)"',s):
        if not path.startswith(('http','#')):
            assert (here/unquote(path.split('#')[0])).is_file(),path
    print(len(items),'comparisons,',len(manifest)-len(extra),'panels,',len(checked),'distinct source files hashed.')
if __name__=='__main__':write()
