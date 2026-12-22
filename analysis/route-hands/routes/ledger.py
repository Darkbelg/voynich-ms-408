"""List originals only. Vatican page images and IIIF examples have their own manifests."""
import csv,hashlib,re
from pathlib import Path
day='2026-12-17'
def rows(path):
 return list(csv.DictReader(open(path)))
with open('sources.csv','w') as f:
 w=csv.writer(f);w.writerow(['local','url','credit','retrieved_or_verified','version_or_locator','status','sha256'])
 def add(p,url,credit,loc,status='downloaded',sha=None):
  digest=hashlib.sha256(Path(p).read_bytes()).hexdigest()
  if sha:assert sha==digest,p
  w.writerow([p,url,credit,day,loc,status,digest])
 for r in rows('../../../index.csv'):
  if r['yale_label'] in ['103r','104v','77r']:
   add('../../../'+r['file'],r['yale_original_url'],'Yale University Library, Beinecke','MS 408 f'+r['yale_label']+' • '+r['image_id'],'existing • verified',r['sha256'])
 seen=set()
 for name in ['voyages','pages','supplement']:
  for r in rows('../'+name+'.csv'):
   p=r['local']
   if p in seen or p=='sources/page_92a.html':continue
   seen.add(p)
   if re.search(r'(index-online\.html|/journey/(flanders|alexandria|beirut)\.html|map_(flanders|alexandria|beirut)\.gif|/page_92[ab]\.html|092[ab]_o(_small\.png|\.jpg))$',p):
    add('../'+p,r['original'],r['source'],'Dibner Institute 2005 • '+Path(p).name,'existing • retrieved '+r['downloaded'],r['sha256_or_error'])
 for p,url,credit,loc in [
 ('riva.pdf','https://edizionicafoscari.unive.it/media/pdf/article/quaderni-veneti/2020/1/art-10.30687-QV-1724-188X-2020-01-001.pdf','Stefano Cristelli & Mario Wild, Quaderni Veneti 9 (2020)','p. 12 fig. 2 • APV 76 fasc. 14a c.2r'),
 ('excerpt.jpg','https://www.adfontes.uzh.ch/media/files/3_Training/3375_Metzgersatzung.jpg','Ad fontes, University of Zurich • Stadtarchiv St Gallen','StadtASG/1/1/610 p. 27'),
 ('archive.html.txt','https://www.stadtarchiv.ch/transkriptionsuebung/metzgerzunftsatzung/','Stadtarchiv St Gallen','exercise')]:
  add('../../historical-controls/sources/'+p,url,credit,loc,'existing • verified')
 for p,url,credit,loc in [
 ('datini.pdf','https://www.usfi.eu/wp-content/uploads/2025/07/10-marzo-2025-archivio-datini_compressed-1.pdf','Chiara Marcheschi • Archivio di Stato di Prato','2025 presentation p. 21'),
 ('venice-000.jpg','https://www.usfi.eu/wp-content/uploads/2025/07/10-marzo-2025-archivio-datini_compressed-1.pdf#page=21','Archivio di Stato di Prato • Datini 928 insert 13 code 114225','JPEG object 452'),
 ('visconti.html','https://dbourdeau.github.io/cyphersolver/visconti1446.html','Daniel Bourdeau • Cyphersolver','29 October 2026'),
 ('visconti1446_f8.jpg','https://dbourdeau.github.io/cyphersolver/visconti1446_f8.jpg','Daniel Bourdeau • reproduction from BnF','italien 1584 f. 8')]:
  add('../italy/originals/'+p,url,credit,loc,'existing • retrieved '+day)
 add('../east/cairo.html','https://www.christies.com/en/lot/lot-6500522',"Christie's",'auction 22663 lot 20 (2024)','existing • retrieved '+day)
 for j,url in enumerate(re.findall('<(https://www.christies.com/lot-images/[^>]+)>',Path('../east/notes.md').read_text())):
  add('../east/'+str(j)+'.jpg',url,"Christie's",'22663 lot 20 • gallery '+str(j),'existing • retrieved '+day)
 for p,url,credit,loc in [
 ('urb.html','https://digi.vatlib.it/view/MSS_Urb.gr.76','Biblioteca Apostolica Vaticana','Urb.gr.76 viewer shell'),
 ('urb.json','https://digi.vatlib.it/iiif/MSS_Urb.gr.76/manifest.json','Biblioteca Apostolica Vaticana','Urb.gr.76 IIIF manifest'),
 ('stefec-index.html','https://pinakes.irht.cnrs.fr/notices/bibliographie/GT8FJF5S/','Pinakes • IRHT-CNRS','Stefec 2012 • Codices Manuscripti 85–86 • index'),
 ('pinakes-47544.html','https://pinakes.irht.cnrs.fr/notices/cote/47544/','Pinakes • IRHT-CNRS','Bywater 4 • Diktyon 47544'),
 ('pinakes-66543.html','https://pinakes.irht.cnrs.fr/notices/cote/66543/','Pinakes • IRHT-CNRS','Urb.gr.76 • Diktyon 66543'),
 ('byzrev.pdf','https://ejournals.uni-muenster.de/byzrev/article/download/4710/4812','Caroline Macé • ByzRev 05.2023.009','p. 72 • Holkham gr. 110 lead only'),
 ('iiif.html','https://iiif.io/api/image/2.1/','IIIF Consortium','Image API 2.1.1 • §4')]:
  add('originals/'+p,url,credit,loc)
 for p,url,credit,loc in [
 ('rome-response.html','https://austriaca.at/0xc1aa5572%200x002ea516.pdf','Rudolf S. Stefec • ÖAW','RHM 54 (2012) p. 129 n. 147 • login response'),
 ('stefec-www','https://www.austriaca.at/0xc1aa5572%200x002ea516.pdf','Rudolf S. Stefec • ÖAW','login response'),
 ('stefec-doi','https://doi.org/10.1553/rhm54s95','Rudolf S. Stefec • ÖAW','DOI • login response'),
 ('stefec-fragments.txt','https://austriaca.at/0xc1aa5572%200x002ea516.pdf#page=35','Rudolf S. Stefec • ÖAW','short excerpts only • p. 129 n. 147'),
 ('bywater.html','https://medieval.bodleian.ox.ac.uk/catalog/manuscript_2020','Bodleian Libraries','Bywater 4 • verification screen'),
 ('cagb.html','https://cagb-digital.de/diktyon/47544','Berlin-Brandenburgische Akademie der Wissenschaften','Diktyon 47544 • verification screen')]:
  add('originals/'+p,url,credit,loc,'unavailable • see locator')
 for i in [3375,3376]:
  add('originals/'+str(i)+'-1.jpg','https://stadtarchiv.ch/inhalt/'+str(i)+'-1.jpg','Stadtarchiv St Gallen','StadtASG/1/1/610 p. 27 • ancillary exercise illustration')
