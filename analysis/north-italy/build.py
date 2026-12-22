"""Generate the searchable catalogue and paired local and institutional links."""
import csv,os
from pathlib import Path
from html import escape as h
os.chdir(Path(__file__).parent)
def read(file):
    with open(file,encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
sources={}
for table in [*sorted(Path().glob('*/sources.tsv')),Path('origins/images.tsv'),Path('uk/MS19-images.tsv')]:
    for row in read(table):
        path,url=list(row.values())[:2]
        if path and row['sha256']:
            sources[(table.parent/path).resolve()]=url
records=read('catalogue.tsv')
assert len(set(r['id'] for r in records))==len(records)
def web(file):
    path,sep,frag=file.partition('#')
    assert Path(path).is_file(),file
    return sources[Path(path).resolve()]+sep+frag
def link(file,name,cls=''):
    return f'<a class="{cls}" href="{h(file)}">{h(name)}</a>'
def pair(file,label):
    return '<span class="pair">'+link(file,label)+f'<a class="source" href="{h(web(file))}" aria-label="{h(label)} original online" title="Original online">↗</a></span>'
def record(r,n):
    files=[s.split('=',1) for s in r['local'].split(';')]
    links=''.join(pair(file,label) for label,file in files)
    reading=link(r['notes'],'Notes')+' '+(link(r['viewer'],'Open reader','reader') if r['viewer'] else '')
    city,ref=r['shelfmark'].split(' · ',1)
    title=link('#'+r['id'],ref)
    return f"""<article id="{r['id']}" data-topics="{r['subjects']}" data-scope="{r['scope']}">
    <div><div class="eyebrow">{n:02d} &nbsp; {city} · {r['scope']}</div>
    <h3>{title}</h3><div class="date">{r['date']}</div><div class="place">{r['origin']}</div>
    <div class="small">{' · '.join(r['subjects'].split())}</div></div>
    <div><p>{h(r['passage'])}</p><p class="limit">{h(r['qualification'])}</p>
    <div class="links">{links}</div></div><div class="reading"><div class="small">{r['evidence']}</div>{reading}</div></article>"""
sets=[
 ('Florence · BL 2 106','When should the herb be picked?', 'A fertility remedy and a snakebite treatment both include lunar instructions for gathering an herb. The fifteen days in entry 61 tell the woman how long to eat it.', 'herbals/index.html#61', [
 ('59v · Conception, then protection','herbals/derived/firenze-126-detail.jpg','herbals/originals/firenze/0126.jpg'),
 ('56v · Snakebite','herbals/derived/firenze-120-detail.jpg','herbals/originals/firenze/0120.jpg')]),
 ('Montpellier · H 277','One name in three settings','Read colu[m]bina in an ordinary herbal, under Taurus for the eyes, and under Venus for a root worn around the neck. The name recurs while the instructions change. Brackets expand an abbreviation.', 'origins/index.html#069',[
 ('17v · Herbal synonyms','origins/derived/alias.png','origins/originals/h277/040.jpg'),
 ('32r · Taurus','origins/derived/taurus.png','origins/originals/h277/069.jpg'),
 ('36v · Venus','origins/derived/venus.png','origins/originals/h277/078.jpg')]),
 ('New York · Morgan M.355','Two purposes on one leaf','The concentric dial includes movable feasts. The reverse assigns signs to body parts. Compare both before giving an unfamiliar zodiac a single purpose.', 'us/index.html#m355-3r',[
 ('9r · Calendar wheel','us/originals/m355/m355.009r.jpg','us/originals/m355/m355.009r.jpg'),
 ('9v · The body','us/originals/m355/m355.009v.jpg','us/originals/m355/m355.009v.jpg')])]
def feature(i,detail):
    ref,title,txt,view,images=detail
    figures=''
    for caption,img,full in images:
        figures+=f'<figure><a href="{img}"><img alt="{caption}" src="{img}"></a><figcaption>{pair(full,caption)}</figcaption></figure>'
    return f'<section class="study" id="study{i}" {"" if i==0 else "hidden"}><div class="intro"><span class="eyebrow">{ref}</span><h2>{title}</h2><p>{txt}</p>{link(view,"Open reader","reader")}</div><div class="photos">{figures}</div></section>'
template=Path('layout.html.in').read_text()
Path('index.html').write_text(template.replace('STUDIES',''.join(feature(i,item) for i,item in enumerate(sets))).replace('RESULTS','\n'.join(record(r,i) for i,r in enumerate(records,1))))
with open('passages.tsv','w',encoding='utf-8',newline='') as f:
    out=csv.writer(f,delimiter='\t')
    out.writerow(['id','shelfmark','location','offline','original'])
    for r in records:
        for item in r['local'].split(';'):
            label,file=item.split('=',1)
            out.writerow([r['id'],r['shelfmark'],label,file,web(file)])
