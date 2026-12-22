from pathlib import Path
import csv,hashlib,subprocess,re,urllib.parse
date='2026-12-18'
reg=[]
def add(path,url,author,version,when=date,sha=None):
 data=Path(path).read_bytes()
 digest=hashlib.sha256(data).hexdigest()
 if sha: assert digest==sha,(path,digest)
 reg.append((path,url,author,version,when,digest))
for row in csv.DictReader(open('../../../index.csv')):
 if 121<=int(row['order'])<=126:
  add('../../../'+row['file'],row['yale_original_url'],'Yale University Library, Beinecke MS 408',row['image_id'],'unknown, existing TIFF',row['sha256'])
for row in csv.DictReader(open('../../bouchard-overlap/sources.csv')):
 path=row['local_path']
 if '2026-11-18-carte-sept-etoiles/' in path and Path(path).name in ['RAPPORT.md','bnf-arabe5036-f118v.jpg','bnf-arabe5036-f28r.jpg','TEMOIN.md','NOMS-ARABES.md']:
  url=row['original_url']
  if 'f118v.jpg' in path:url='https://www.cosmosophie.fr/uploads/medias/abd-al-ra-m-n-ibn-umar-taureau-69064813a537d443850082.jpg'
  if 'f28r.jpg' in path:url='https://webspace.science.uu.nl/~gent0113/alsufi/images/bnf/uma_1.jpg'
  add('../../bouchard-overlap/'+path,url,'BnF via Bouchard' if '.jpg' in path else row['publisher'],row['commit'],row['retrieval_date'],row['sha256'])
a='../../reproductive-tests/04-astronomy/'
for row in csv.DictReader(open(a+'fixed/sources.csv')):
 if Path(row['path']).name in ('cracks.pdf','1657.jpg','f68r1-interpretation.jpg','f68r2-interpretation.jpg','f68r3-interpretation.jpg'):
  add(a+'fixed/'+row['path'],row['url'],row['author_institution'],row['version'],row['retrieved'],row['sha256'])
b='../../decipherment-review/01-attempts/'
r=next(csv.DictReader(open(b+'bax/sources.csv')))
add(b+r['source'],r['url'],r['author'],r['version']+' via Project Avalon, see original register',r['retrieved'],r['sha256'])
add(a+'originals/803-web-extract.txt','https://stephenbax.net/?p=803','Stephen Bax / Marco Ponzi','2014 partial web reader capture in 04-astronomy')
add('originals/VII.pdf','https://www.ehumanista.ucsb.edu/sites/default/files/sitefiles/publications/confessio_amantis/VII.pdf','John Gower, Robert Payn, eds Antonio Cortijo Ocaña and Maria do Carmo Correia de Oliveira','eHumanista Book VII bilingual edition')
base='https://www.bphv.eu'
pub='Bibliotheca Philosophica Virtualis, Università di Napoli L’Orientale'
add('originals/bphv.html',base+'/en/content/liber-de-quindecim-stellis',pub,'Liber de quindecim stellis')
add('originals/crawford.pdf',base+'/sites/default/files/digital_pdf/Liber%20de%20quindecim%20stellis%20crawford%203.pdf',pub,'Crawford 3.14, 14-page reproduction')
for x in re.findall(r'(?:href|src)="([^"]+\.(?:jpg|avif|png)(?:\?[^"]*)?)"',Path('originals/bphv.html').read_text()):
 url=urllib.parse.urljoin(base,x)
 path='originals/'+url.split('/')[-1].split('?')[0]
 if '1024x1024' in url:path=path.replace('originals/','originals/full-')
 if not Path(path).exists():subprocess.run(['curl','-fsSL',url,'-o',path],check=True)
 add(path,url,pub,'page image')
getty='https://media.getty.edu/iiif/image/6a61e06a-e215-467c-b396-1b0f50665ddb/full/'
for fname,url in [('getty.html','https://www.getty.edu/art/collection/object/1096PY'),('getty.jpg',getty+'full/0/default.jpg'),('getty-thumb.jpg',getty+'!300,300/0/default.jpg')]:
 add('originals/'+fname,url,'J. Paul Getty Museum, Virgil Master','Ms. 72, f. 22v (2003.25.22v), Paris c. 1405')
with open('sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['local_path','original_url','author_institution','version','retrieved','sha256'])
 w.writerows(reg)
