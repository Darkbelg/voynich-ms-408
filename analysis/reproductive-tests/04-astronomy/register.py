from pathlib import Path
import csv,hashlib,os
today='2026-12-18'
rows=[]
def record(p,url,who,version,date=today,notes='',digest=''):
    p=Path(p)
    value=hashlib.sha256(p.read_bytes()).hexdigest()
    if digest: assert value==digest,p
    rows.append([os.path.relpath(p),url,who,version,date,value,notes])
def imported(path,match,columns,root=None):
    f=Path(path)
    for r in csv.reader(f.open()):
        if r and match(r[0]):
            record((Path(root) if root else f.parent)/r[0],r[1],r[columns[0]],r[columns[1]] if columns[1] else 'as archived',r[columns[2]],digest=r[columns[3]])
for r in csv.DictReader(open('../../../index.csv')):
    if 121<=int(r['order'])<=135 or r['order']=='158':
        record(Path('../../..')/r['file'],r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'unknown, existing TIFF','Accessed or included for linked comparisons 2026-12-18',r['sha256'])
for sub in ['early','bax']:
    path='../../decipherment-review/01-attempts/'
    imported(path+sub+'/sources.csv',lambda s:s.endswith(('dimperio.pdf','bax-2014.pdf')),[2,4,3,5],path)
imported('../../vessel-comparison/sources.csv',lambda s:s.endswith(('ZL3b-n.txt','IT2a-n.txt')),[2,4,3,5])
for s in ('pages','voyages'):
    imported('../../route-hands/'+s+'.csv',lambda s:s.endswith(('130b_o.jpg','131b_o.jpg','130b.html','131b.html')) and 'michael' in s,[2,None,3,4])
imported('../../figures/sources.csv',lambda s:s.endswith(('helios300.jpg','vatg1291.html','670079.pdf')),[4,2,5,3])
for s in ['moon-faces','scan-126']:
    imported('../../sky/'+s+'/sources.csv',lambda s:s in ('originals/q09.html','originals/q10.html'),[2,4,3,5])
B=Path('../../bouchard-overlap/originals/research')
imported('../../bouchard-overlap/sources.csv',lambda s:any(q in s for q in ['-carte-sept-etoiles/','-f69v-mansions/','-sept-astres/','-calendrier-syllabique/','-degres-et-astres/','-astres-et-humeurs/','-bax/']) and Path(s).name in ['RAPPORT.md','HISTOIRE.md','LECTURE.md','SOURCES.md','comparaisons.csv','sept-astres-schedel.json','NOMS-ARABES.json','bnf-arabe5036-f118v.jpg','folio-VIr-noms.jpg','folio-Vv-spheres.jpg','folio-Vv-page.jpg','folio-VIr-page.jpg'],[2,4,3,5])
for r in csv.DictReader(open(next(B.glob('*astres-et-humeurs/comparaisons.csv')))):
    p=Path('originals')/(r['copy']+r['folio']+'.jpg')
    if p.exists():record(p,r['scan'],dict(M='Bayerische Staatsbibliothek, Cgm 730',H='Heidelberg University Library, Cpg 291',P='Penn Libraries, LJS 463')[r['copy']],r['folio'],digest=r['sha256'])
record('originals/stolfi.txt','https://www.voynich.nu/q09/f068r3_tr.txt','Jorge Stolfi and contributors','f68r3 annotated interlinear, 1998')
rev='9cdd099422878e1524b9a5be6ba7674359999ba6'
record('originals/planets.zip','https://codeload.github.com/oshfdk/f67r2planets/zip/'+rev,'oshfdk',rev,notes='Repository with images')
for id_,author,date in [(803,'Stephen Bax and Marco Ponzi','2014-04-02'),(1128,'Stephen Bax','2014-10-18'),(1550,'Derek Vogt via Stephen Bax','2015-07-01 with 2016 addendum'),(1942,'Marco Ponzi via Stephen Bax','2017-01-17')]:
    record(f'originals/{id_}-web-extract.txt',f'https://stephenbax.net/?p={id_}',author,date,notes='Web text extract only. Direct HTML HTTP 403. Figures, attachments and full discussions missing. Encoding damage and unrelated links in retrieved text.')
record('originals/pelling.html','https://ciphermysteries.com/2017/08/10/cisiojanus-july-voynich-crib','Nick Pelling','2017-08-10',notes='Article figure separately saved at full linked size. Remote site furniture omitted.')
record('originals/leo.jpg','https://ciphermysteries.com/wp-content/uploads/sites/6/2015/06/voynich-crown-in-leo.jpg','Nick Pelling via Cipher Mysteries','linked Leo detail')
for p,url,why in [('originals/brumbaugh.html','https://www.jstor.org/stable/751135','client challenge'),('originals/chicago-response','https://www.journals.uchicago.edu/doi/pdfplus/10.2307/751135','HTTP 403')]:
    record(p,url,'Robert S. Brumbaugh, Journal of the Warburg and Courtauld Institutes','1976, DOI 10.2307/751135',notes='No paper. Access response only, '+why)
rows.append(['','https://stephenbax.net/wp-content/uploads/2014/10/Possible-star-names-in-the-Voynich-Manuscript-Folios-68r1-3.docx','Stephen Bax','2014',today,'','HTTP 403, not saved'])
with open('sources.csv','w') as f:
    o=csv.writer(f)
    o.writerow(['local_path','original_url','author_institution','version','retrieved','sha256','limits'])
    o.writerows(rows)
print(len(rows))
