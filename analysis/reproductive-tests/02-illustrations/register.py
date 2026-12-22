from pathlib import Path
import csv,hashlib,os
from overview import rows
S=[]
def add(p,u,a,v,d,h,status='saved'):
 if h:
  assert Path(p).is_file() and hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
 else:p=''
 S.append((p,u,a,v,d,h,status))
for i in range(126,155):
 r=rows[i]
 add('../../../'+r['file'],r['yale_original_url'],'Yale University Library, Beinecke MS 408',str(i)+' / '+r['yale_label']+' / '+r['image_id'],'unknown, on disk by 2026-12-17',r['sha256'])
for p,u,a,v,d,h,s in csv.reader(open('retrievals.csv')):
 add(p,u,a,v,d,h,s)
for r in csv.DictReader(open('german/sources.csv')):
 add('german/'+r['path'],r['url'],r['institution_or_attribution'],r['version'],r['retrieved'],r['sha256'],r['status'])
for f in ['figures/green-history','headwear','bouchard-overlap','decipherment-review/01-attempts','figures']:
 root='../../'+f+'/'
 for r in csv.reader(open(root+'sources.csv')):
  p=root+r[0]
  if f=='figures/green-history' and r[0] and ('valencia-' in p or 'g74.012r' in p or 'morgan.html' in p):add(p,*r[1:7])
  if f=='headwear' and r[0].startswith('originals/fit'):add(p,r[1],r[2]+' / '+r[3],r[5],r[4],r[6])
  if f=='bouchard-overlap' and r[0] in ['originals/research/2026-11-18-'+q for q in ['gestes-des-bains/RAPPORT.md','gestes-des-bains/temoin/RAPPORT.md','gestes-des-bains/temoin/photos.json','baigneuses-et-conduits/RAPPORT.md','baigneuses-et-conduits/temoin/RAPPORT.md','gestes-des-bains/temoin/PROTOCOLE.md']]:add(p,r[1],r[2],r[4],r[3],r[5])
  if r[0]=='early/dimperio.pdf':add(p,r[1],r[2],r[4],r[3],r[5])
  if r[0] in ['originals/q13.html','originals/670079.pdf']:add(p,r[1],r[4],r[2],r[5],r[3])
with open('sources.csv','w') as f:
 w=csv.writer(f);w.writerow(['local_path','original_url','author_institution','version','retrieved','sha256','status']);w.writerows(S)
with open('sources.md','w') as f:
 f.write('# Offline originals and public sources\n\n[Full CSV with SHA-256, retrieval dates and failed requests](sources.csv) · [Rectangles](crops.csv) · [Report](report.md)\n\nThe full images in each comparison series are kept as supplied. No whole codex is implied except the existing Yale archive. Follow the local image links for offline use. Catalogue scripts, navigation and external viewers may require a connection. Vatican images are for study. See the [library record](originals/pal.html) before reuse. Valencia photographs are CC BY-NC 3.0 per the [archived comparison](../../figures/green-history/comparison/index.html).\n\n|Local original|Source|Version|\n|---|---|---|\n')
 for p,u,a,v,d,h,s in S:
  if p:f.write(f'|[{Path(p).name}]({p})|[{a}](<{u}>)|{v}'+(' · '+s if 'challenge' in s else '')+'|\n')
known={r[0] for r in S}
assert not {str(p) for p in Path('originals').glob('*')}-known
assert not {r['original'] for r in csv.DictReader(open('crops.csv'))}-known
print('verified',sum(bool(r[0]) for r in S),'registered files,',sum(not r[0] for r in S),'unavailable slots')
