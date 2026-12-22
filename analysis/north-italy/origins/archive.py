from pathlib import Path
import hashlib, csv, concurrent.futures, requests, re, datetime
from urllib.parse import urljoin
root=Path(__file__).parent
files=[
 ("h277.pdf","https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/related/583/pdf","Bibliothèques des Universités de Montpellier, SCDI","H 277 whole manuscript PDF"),
 ("manifest.json","https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/012583/manifest.json","Université de Montpellier","H 277"),
 ("manifest-irht.json","https://api.irht.cnrs.fr/ark:/63955/fz0wntd3wohk/manifest.json","IRHT-CNRS","H 277"),
 ("folia-583.html","https://folia.scdi-montpellier.fr/recherche-folia/583","Montpellier SCDI","Folia, MS H 277, 583"),
 ("montpellier.html","https://ged.biu-montpellier.fr/florabium/jsp/nodoc.jsp?NODOC=2015_DOC_MONT_MBUM_43","Montpellier SCDI","2015_DOC_MONT_MBUM_43"),
 ("norman-uol.pdf","https://uolpress.co.uk/wp-content/uploads/wpallimport/files/pdfs/9781909646568.pdf","Teofilo De Angelis in Bates et al., eds., University of London Press","People, Texts and Artefacts, ISBN 9781909646568, table 3.1 p. 68"),
 ("publisher.html","https://uolpress.co.uk/book/people-texts-and-artefacts/","University of London Press","People, Texts and Artefacts, ISBN 9781909646568"),
 ("hdl.html","https://humanities-digital-library.org/index.php/hdl/catalog/book/normanworlds","University of London","redirect to publisher home, no catalogue record"),
 ("calames-www.html","https://www.calames.abes.fr/pub/ms/D01041393","ABES Calames","D01041393"),
 ("biblissima.json","https://data.biblissima.fr/w/Spécial:EntityData/Q169201.json","Biblissima","Q169201, rev. 2652010, 2026-06-13"),
 ("biblissima.html","https://data.biblissima.fr/entity/Q169201","Biblissima","Q169201, rev. 2652010, 2026-06-13"),
 ("initiale-fr.html","https://initiale.irht.cnrs.fr/codex/8029","IRHT-CNRS","Initiale 8029 (FR)"),
 ("flos.pdf","https://s3.amazonaws.com/arena-attachments/1093068/1d8dff201c371d9e814c95691a9436a5.pdf","David Pingree, ed. Charles Burnett","Journal of the Warburg and Courtauld Institutes 72 (2009), pp. 41–80, Flos naturarum"),
 ("catalogue.pdf","https://archive.org/download/catalogueg01fran/catalogueg01fran.pdf","Catalogue général des manuscrits des bibliothèques publiques des départements, Paris","I (1849), pp. 394–399, no. 277"),
 ("catalogue2.pdf","https://archive.org/download/cataloguegnralde01fran/cataloguegnralde01fran.pdf","Catalogue général des manuscrits des bibliothèques publiques des départements, Paris","I (1849), pp. 394–399, no. 277, alternate copy"),
 ("pingree.pdf","https://catalogustranslationum.org/PDFs/volume07/v07_thessalus_ac.pdf","David Pingree, Catalogus Translationum et Commentariorum","VII, pp. 330–332, Addenda"),
 ("pingree3.pdf","https://catalogustranslationum.org/PDFs/volume03/v03_thessalus.pdf","David Pingree, Catalogus Translationum et Commentariorum","III, pp. 83–86"),
 ("arlima.html","https://arlima.net/mss/france/montpellier/bibliotheque_interuniversitaire/section_medecine/H_277.html","Laurent Brun, ARLIMA","H 277, 14 May 2026"),
 ("rinaldi.pdf","https://www.memofonte.it/home/files/pdf/XVI_2016_RINALDI_FILOLOGIA.pdf","Simona Rinaldi, Studi di Memofonte","XVI, 2016, p. 14 of PDF, n. 47"),
 ("dbbe.html","https://dbbe.ugent.be/manuscripts/15052","Ghent University, Database of Byzantine Book Epigrams","manuscript 15052"),
 ("norman.pdf","https://www.researchgate.net/publication/373840219_Cultural_Transmission_in_the_Norman_Worlds/fulltext/68375ae0df0e3f544f5b9c3e/Cultural-Transmission-in-the-Norman-Worlds.pdf","Cultural Transmission in the Norman Worlds","PDF p. 86"),
 ("initiale.html","https://initiale.irht.cnrs.fr/en/codex/8029","IRHT-CNRS","Initiale 8029"),
 ("arca.html","https://arca.irht.cnrs.fr/ark%3A/63955/md547p88d04d","IRHT-CNRS","ARCA md547p88d04d"),
 ("scriptor.html","https://manuscrits.biu-montpellier.fr/Scriptor_et_Medicus/","Montpellier BU","Scriptor et Medicus"),
 ("calames.html","https://calames.abes.fr/pub/ms/D01041393","ABES Calames","D01041393"),
 ("jonas.html","https://jonas.irht.cnrs.fr/consulter/manuscrit/detail_manuscrit.php?projet=36304","IRHT-CNRS","JONAS 36304"),
 ("folia.html","https://www.scdi-montpellier.fr/patrimoine/folia-la-bibliotheque-numerique/corpus-numerises","Montpellier SCDI","Folia, corpus numérisés"),
]
for name in re.findall(r'<img [^>]*?src="([^"]+)',(root/'originals/arlima.html').read_text()):
 files.append(('assets/'+name.split('/')[-1],urljoin('https://arlima.net',name),'ARLIMA','Webpage image'))
for name in re.findall(r'<img [^>]*?src="([^"]+)',(root/'originals/dbbe.html').read_text()):
 files.append(('assets/'+name.split('/')[-1],urljoin('https://dbbe.ugent.be',name),'Ghent University or CC','Webpage image'))
files.append(('assets/9781909646544_cover-wpv_652x.jpg','https://uolpress.co.uk/wp-content/uploads/2026/09/9781909646544_cover-wpv_652x.jpg','University of London Press','Illustration of cover'))
for name in re.findall(r'<img [^>]*?src="([^"]+)',(root/'originals/folia-583.html').read_text()):
 files.append(('assets/'+('folia-cover.jpg' if '?' in name else name.split('/')[-1]),urljoin('https://folia.scdi-montpellier.fr',name.replace('Https:', 'https:')),'Université de Montpellier, Foli@','Catalogue image 583'))
def get(data):
 fn,url,au,ver=data; file=root/'originals'/fn
 try:
  if not file.exists():
   r=requests.get(url,timeout=(8,90 if fn=='h277.pdf' else 25))
   r.raise_for_status()
   if fn.endswith('.json'): r.json()
   if fn.endswith('.pdf'): assert r.content.startswith(b'%PDF'), 'no PDF'
   file.parent.mkdir(parents=True,exist_ok=True)
   file.write_bytes(r.content)
  print(fn,file.stat().st_size,flush=True)
  return [str(file.relative_to(root)),url,au,datetime.datetime.fromtimestamp(file.stat().st_mtime, datetime.timezone.utc).date(),ver,hashlib.sha256(file.read_bytes()).hexdigest(),'']
 except Exception as e:
  print(fn,str(e)[:100],flush=True);return ['originals/'+fn,url,au,datetime.date.today(),ver,'',str(e)]
with concurrent.futures.ThreadPoolExecutor(5) as pool, (root/'sources.tsv').open('w') as fout:
 w=csv.writer(fout,delimiter='\t');w.writerow(['local_path','original_url','author_or_institution','retrieved_UTC','version','sha256','missing_reason'])
 for r in pool.map(get,files):w.writerow(r);fout.flush()
