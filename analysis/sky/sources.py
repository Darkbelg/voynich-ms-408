from pathlib import Path
import csv,hashlib
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
with open('sources.csv','w') as stream:
 w=csv.writer(stream)
 w.writerow(['local','original','source','version','retrieval','local_access','sha256'])
 for r in csv.DictReader(open('../../index.csv')):
  if int(r['order']) not in [98,*range(121,135)]: continue
  path='../../'+r['file']
  assert digest(path)==r['sha256']
  w.writerow([path,r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'unknown (existing TIFF)','2026-12-17',r['sha256']])
 for r in csv.DictReader(open('../bouchard-overlap/sources.csv')):
  path=r['local_path']
  if not any(path.endswith(s) for s in ['2026-11-18-mois-automne/RAPPORT.md','2026-11-18-carte-sept-etoiles/RAPPORT.md','2026-11-18-carte-sept-etoiles/lecture/LECTURE.md','2026-12-12-unites-de-lecture/images/ETOILES_RESULTAT.md','2026-11-18-nombres-et-reperes/marge/README.md','2026-11-18-nombres-et-reperes/RAPPORT.md','2026-11-18-etoile-en-images/RAPPORT.md','2026-11-18-sept-astres/RAPPORT.md','2026-12-14-calendrier-syllabique/RAPPORT.md','2026-12-14-degres-et-astres/RAPPORT.md','2026-11-18-etoile-ou-figure/RAPPORT.md','2026-12-18-listes-et-nombres/RAPPORT.md']):continue
  p='../bouchard-overlap/'+path
  assert digest(p)==r['sha256']
  w.writerow([p,r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],'2026-12-17',r['sha256']])
