import csv,hashlib,os
from pathlib import Path
root=Path('../../..')
today='2026-12-18'
d=root/'analysis/dictionary/09-structures'
with open('sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow('local original institution retrieval accessed version sha256 usage'.split())
 def add(p,usage,url='local project',org='MS 408 project',date='local',ver='snapshot by hash',sha=None):
  actual=hashlib.sha256(p.read_bytes()).hexdigest()
  if sha: assert actual==sha,p
  w.writerow([os.path.relpath(p),url,org,date,today,ver,actual,usage])
 for r in csv.DictReader(open(root/'index.csv')):
  n=int(r['order'])
  if n in [133,134,135,136,139,140,141,142,143,144,151,152,153,154]:
   add(root/r['file'],{136:'A',140:'B',153:'C',142:'D',133:'E',139:'F',151:'G'}.get(n,'survey only'),r['yale_original_url'],'Yale University Library, Beinecke MS 408','unknown, pre-existing',r['image_id'],r['sha256'])
 for p in ['index.csv','manifest.json','HANDOFF.md','handoff/02-green-and-medicine.md','handoff/04-files-and-reproduction.md','analysis/figures/fertility/comparison/report.md','analysis/reconstruction/09-pictures/report.md','analysis/dictionary/coordination/README.md']:
  add(root/p,'background / provenance')
 for p in ['contract.md','reservation.md','method.md','prior.md','report.md','meaning/report.md','meaning/sites.tsv','meaning/entries.tsv','occurrences.csv','boxes.csv']:
  add(d/p,'dictionary guidance or selected entries, read only')
 b=root/'analysis/bouchard-overlap'
 for r in csv.DictReader(open(b/'sources.csv')):
  if r['local_path'] in ['originals/research/'+a for a in ['2026-11-18-gestes-des-bains/RAPPORT.md','2026-12-15-encre-seule/METHODS.md','2026-12-10-etiquettes-et-objets/RAPPORT.md']]:
   add(b/r['local_path'],'prior work, selected lines or headings',r['original_url'],r['publisher'],r['retrieval_date'],r['commit'],r['sha256'])

