"""Recompute source checksums and verify report links. Run from brussels/."""
from pathlib import Path
import csv, hashlib, re
records={}
def add(filename,url,author,edition,location):
    f=Path(filename if filename.startswith('../') else 'originals/'+filename)
    records[str(f)]=[url,author,edition,location]
add('../originals/intrigues.html','https://astra-voynich.burblingblock8.chatgpt.site/intrigues.html','Valery35','Live English ASTRA page, same §4 as commit 2818b15c1166f3a17811a68da9890e1017d77456','§4, lines 22–59')
for key,author,edition,location in [
    ('cataloguedesman01brus','Bibliothèque royale des ducs de Bourgogne','Catalogue des manuscrits, vol. 1 (1842), Internet Archive scan 2013','p. CCLIV, Viglius 186 (PDF 274) and p. 102, 5097–99 (PDF 426)'),
    ('bibliothquepro00barr','J.-B. Barrois','Bibliothèque protypographique (1830), Internet Archive scan 2011','Bruges heading (PDF 179) and p. 161, no. 1039 (PDF 219)')]:
    add(key+'.pdf',f'https://archive.org/download/{key}/{key}.pdf',author,edition,location)
add('kbr-1429156','https://uurl.kbr.be/1429156','KBR','KBR resolver 1429156','iframe for Calcoen')
add('calcoen.pdf',re.search('iframe src="([^"]+)',Path('originals/kbr-1429156').read_text())[1],'Roger Calcoen / Centre national d’histoire des sciences / KBR','Inventaire des manuscrits scientifiques de la Bibliothèque royale Albert Ier, vol. II (1971), combined KBR PDF dated 2015-12-02','II, p. 11, no. 150 (PDF 149)')
add('wijsman.pdf','https://mek.oszk.hu/07400/07400/07400.pdf','Hanno Wijsman / Országos Széchényi Könyvtár','De Bibliotheca Corviniana, Budapest 2009, pp. 121–134','p. 130 nn. 44–45 (PDF 132)')
for n,loc in [(1463,'Introduction and table of contents'),(1466,'Chapter I, §§10–13, notes 39 and 45'),(2947,'Annex 3 §§38–40'),(2949,'List of inventory abbreviations'),(2950,'Inventory 1, §§1–2 and [36] §§174–180')]:
    add('nicoud-'+('efr' if n==1463 else str(n))+'.html',f'https://books.openedition.org/efr/{n}','Marilyn Nicoud / École française de Rome','Les régimes de santé au Moyen Âge, 2007, OpenEdition 2016-01-13, DOI 10.4000/books.efr.1448',loc)
add('kbr-library.html','https://www.kbr.be/en/the-library-of-the-dukes-of-burgundy-centuries-old-splendor-now-digitally-accessible/','KBR','2025-08-08','279 manuscripts preserved at KBR, collection search link')
for url in set(re.findall(r'src="(https://www.kbr.be/wp-content/uploads/[^"]+?\.jpg)"',Path('originals/kbr-library.html').read_text())):
    add(url.split('/')[-1],url,'KBR / Creativeroom, Simon Beuzart' if 'creativeroom' in url else 'KBR','KBR article assets','KBR collection page, '+url.split('/')[-1])
for f,path,loc in [
    ('belgica.html','BELGICA/','Librairie des ducs de Bourgogne link'),
    ('belgica-burgundy.jpg','BELGICA/basicimagedownload.ashx?itemGuid=F4BF841B-0816-4698-BA70-2D2F64BD4A51','Collection thumbnail, not 5097–99'),
    ('belgica-query.html','BELGICA/search.aspx?SC=GALERIE&QUERY=5097&_lg=en-GB','Search page, lines 1236–1241'),
    ('portal-front-all.js','ui/250297330004/plug-in/portal/portal-front-all.js','Search form support'),
    ('search-list.js','ui/250297330004/plug-in/portal/front/search-list/search_list.js','Search endpoint, lines 199–206')]:
    add(f,'https://belgica.kbr.be/'+path,'KBR / Belgica','public portal, UI 250297330004',loc)
import json
from PIL import Image
for f,url,version,loc in [
    ('belgica-query.json','https://belgica.kbr.be/BELGICA/Portal/Recherche/Search.svc/Search','POST derived/belgica-request.json','d.Results[0], PrimaryDocs[0], Resource.RscId 18296027'),
    ('kbr-5097.html','https://belgica.kbr.be/BELGICA/doc/SYRACUSE/18296027/traites-medicaux-ms-5097-99','SYRACUSE 18296027','Collation, 36 f.'),
    ('kbr-1737989.html','https://uurl.kbr.be/1737989','Resolver 1737989','iframe for Mirador'),
    ('kbr-mirador-30364.html','https://iiif-viewer.kbr.be/mirador/30364','Mirador shell 1.0.1','data-manifest'),
    ('kbr-5097-manifest.json','https://iiif.kbr.be/manifest/v3/30364','IIIF Presentation 3, 30364, CC0','items[0] through items[81]')]:
    add(f,url,'KBR',version,loc)
canvases=json.loads(Path('originals/kbr-5097-manifest.json').read_text())['items']
assert len(canvases)==82
for i,canvas in enumerate(canvases,1):
    f=f'5097-99/p{i:02}.jpg'
    img=canvas['items'][0]['items'][0]['body']
    with Image.open('originals/'+f) as im: im.verify()
    folio=''
    if 5<=i<=78:
        n=(i-3)//2+int(i>=21)
        folio=f', f. {n}'+('r' if i%2 else 'v')
    add(f,img['id'],'KBR','5097–99, IIIF manifest 30364, CC0, full/max JPEG',f'canvas p{i}{folio}')
assert not (set(str(p) for p in Path('originals').rglob('*') if p.is_file())-records.keys())
with Path('sources.tsv').open('w',newline='') as out:
    table=csv.writer(out,delimiter='\t',lineterminator='\n')
    table.writerow(['local_path','original_url','author_or_institution','edition','location','retrieval_utc','bytes','sha256'])
    for filename,r in sorted(records.items()):
        p=Path(filename)
        with p.open('rb') as src: sha=hashlib.file_digest(src,'sha256').hexdigest()
        table.writerow([filename,*r,'2026-12-21',p.stat().st_size,sha])
for report in ['README.md','access.md']:
    for link in re.findall(r'\]\((?!https?://)([^)]+)\)',Path(report).read_text()):
        path,_,frag=link.partition('#')
        assert Path(path).exists(),link
        if frag and not frag.startswith('page='): assert 'id="'+frag+'"' in Path(path).read_text(),link
print(len(records),'sources and both reports checked')
