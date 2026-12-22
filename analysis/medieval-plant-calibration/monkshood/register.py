from pathlib import Path
import csv,hashlib
def read(p):return list(csv.DictReader(open(p)))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
prior=Path('../../medieval-plant-calibration-independent/originals')
base=Path('../../bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/catalogues')
out=[]
def add(p,u,a,v,t='2026-12-18'):
 out.append([str(p),u,a,t,v,sha(p)])
for r in read(base/'documents.csv'):
 k=r['file']
 if k in ['m652','nap','jac']:
  add((prior if k=='m652' else Path('originals'))/(k+'.html'),r['url'],'Purdue University','Herbal Images, set 8')
add(prior/'index.html','https://tulip.hort.purdue.edu/herbalimages/','Purdue University','Herbal Images, line 96')
add('originals/morgan.html','https://ica.themorgan.org/manuscript/page/8/143825','Morgan Library & Museum','M.652 fol. 5r, catalogue')
add('originals/m652.005r.jpg','https://ica.themorgan.org/icaimages/6/m652.005r.jpg','Morgan Library & Museum','M.652 fol. 5r, mid-10th century')
add('originals/bericht.pdf','https://sammlungen.ub.uni-frankfurt.de/botanik/download/pdf/4646891','Ferdinand Cohn / UB Frankfurt','Über Mandragora, p. 291, PDF 8, 19th century')
add('originals/sauteria.pdf','https://www.zobodat.at/pdf/Sauteria_18_0187-0208.pdf','Petra Hudler / ZOBODAT','Sauteria 18 (2009), table 2, PDF 7')
for r in read('../../reproductive-tests/visual-interpretation/sources.csv'):
 p,u,a,t,v,h=r.values()
 if p in ['originals/monkshood.avif','originals/monkshood.html']:
  add(Path('../../reproductive-tests/visual-interpretation')/p,u,a,v,t)
  assert out[-1][-1]==h
r=next(r for r in read('../../../index.csv') if r['yale_label']=='41v')
add('../../../'+r['file'],r['yale_original_url'],'Yale University','MS 408 f41v','in archive by 2026-12-17')
assert out[-1][-1]==r['sha256']
for r in read('../../bouchard-overlap/sources.csv'):
 if r['local_path'].endswith(tuple('2026-12-14-manuscrits-apparentes/catalogues/'+f for f in ['documents.csv','hash-external.csv','external.csv'])):
  add(Path('../../bouchard-overlap')/r['local_path'],r['original_url'],r['publisher'],r['commit'],r['retrieval_date'])
  assert out[-1][-1]==r['sha256']
with open('sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow('file url author_or_institution retrieval version_or_locator sha256'.split())
 w.writerows(out)
