from pathlib import Path
import csv,hashlib
info={'ia.html':('University of Pennsylvania via Internet Archive','LJS 198 catalogue'),'ljs198.pdf':('University of Pennsylvania via Internet Archive','LJS 198, 43 pages, Spain 1350–1380'),'penn.html':('University of Pennsylvania, BiblioPhilly','LJS 198, abstract and origin'),'kit.pdf':('Michael W. Mönnich','Geschichte der Pharmazie 60 (2008) no. 1/2, PDF p. 4'),'akm.html':('Aga Khan Museum','AKM567 and AKM568'),'akm.jpg':('Aga Khan Museum','AKM567 and AKM568, CC BY-NC 4.0 CA'),'goo-pure.pdf':('Jill Burke and Wilson Poon','Ambix 71 (2024), pp. 383–384, 388, DOI 10.1080/00026980.2024.2419310')}
with open('sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow('file url author retrieved version sha256'.split())
 for nm,url in csv.reader(open('urls.tsv'),delimiter='\t'):
  if nm in info:
   p=Path('originals')/nm;author,ver=info[nm]
   w.writerow([p,url,author,'2026-12-17',ver,hashlib.sha256(p.read_bytes()).hexdigest()])
 for row in csv.DictReader(open('../plant-label-index/sources.csv')):
  if row['file'].startswith(('../../images/','../../handoff/sources/')):w.writerow(row.values())
 for row in csv.DictReader(open('../bouchard-overlap/sources.csv')):
  if row['local_path'].endswith(('renvois-entre-plantes/composant/BIFEUILLET.md','noms-dans-une-phrase/enumeration/disposition/RAPPORT.md','racines-fourchues/finale-dam/RAPPORT.md','paires-ingredients/rangees/README.md')):
   w.writerow(['../bouchard-overlap/'+row['local_path'],row['original_url'],row['publisher'],row['retrieval_date'],row['commit'],row['sha256']])
