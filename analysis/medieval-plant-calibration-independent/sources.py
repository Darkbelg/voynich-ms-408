from pathlib import Path
import csv,hashlib
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
url='https://tulip.hort.purdue.edu/herbalimages/'
pub='Purdue University, Jules Janick, Anna Whipkey and John Stolarczyk'
date='2026-12-18'
f=open('sources.csv','w')
w=csv.writer(f)
w.writerow('path url creator retrieved version sha256 location'.split())
def add(path,source,creator,day,version,location,expected=None):
    sha=digest(path)
    if expected:assert sha==expected,path
    w.writerow([path,source,creator,day,version,sha,location])
b=Path('../bouchard-overlap')
base=b/'originals/research/2026-12-14-manuscrits-apparentes/catalogues'
for row in read(b/'sources.csv'):
    p=b/row['local_path']
    if (p.parent==base and p.name in ['external.csv','hash-external.csv','documents.csv']) or str(p).endswith(('2026-12-15-feuilles-et-ombelles/METHODS.md','2026-12-14-manuscrits-apparentes/BOTANIQUE.md')):
        add(p,row['original_url'],row['publisher'],row['retrieval_date'],row['commit'],'M.652 or evidence and selection',row['sha256'])
doc,=[x for x in read(base/'documents.csv') if x['file']=='m652']
add('originals/index.html',url+'index.php',pub,date,'web','opening paragraph and collaborators')
add('originals/no-results.html',url+'results.php?manuscript=M652',pub,date,'web','failed lookup, no dot')
add('originals/m652.html',doc['url'],pub,date,'web','sets 1 to 453',doc['sha256'])
hashes={r['item']:r['sha256'] for r in read(base/'hash-external.csv')}
cat=read('catalogue.csv')
assert len(cat)==453
for row in read(base/'external.csv'):
    if row['book']!='m652':continue
    r=cat[int(row['catalogue'])]
    assert row['url']==url+'data/images/'+r['file']
    add('originals/'+r['file'],row['url'],pub+' / Morgan Library & Museum',date,'M.652, Purdue reproduction','set '+r['set']+', f'+r['folio']+' '+r['position'],hashes[row['item']])
for row in read('../../index.csv'):
    if row['order'] in ['57','82']:
        add('../../'+row['file'],row['yale_original_url'],'Yale University, Beinecke','by 2026-12-17 (exact unknown)','MS 408','f'+row['yale_label'],row['sha256'])
for row in read('../reproductive-tests/visual-interpretation/sources.csv'):
    if row['path'].split('/')[-1] in ['foxglove.html','Digitalis_purpurea-flowers.jpg','monkshood.html','monkshood.avif']:
        add('../reproductive-tests/visual-interpretation/'+row['path'],row['url'],row['institution'],row['date'],row['version'],'foxglove line 433 or monkshood Features and photo',row['sha256 or gap'])
for row in read('../reproductive-tests/01-plants/hazards/sources.csv'):
    if row['path']=='originals/aconitum.html':
        add('../reproductive-tests/01-plants/hazards/'+row['path'],row['url'],row['creator'],row['retrieved'],row['version'],'line 377',row['sha256'])
for p in ['../build.py','../template.html','../historical/build.py','../historical/template.html','../early.psv','../middle.psv','../historical/early.psv','../historical/middle.psv','../../Plant matches.csv','../../Historical plant matches.csv','../medieval-plant-calibration/README.md','../medieval-plant-calibration/methods.md','../medieval-plant-calibration/rating.md','../../index.csv']:
    add(p,'','MS 408 project',date+' accessed','project snapshot','score trace, prior test or Yale index')
paper,=[x for x in read(base/'documents.csv') if x['file']=='janick.pdf']
add('originals/janick.pdf',paper['url'],'Janick, Whipkey and Stolarczyk',date,'2013, 41(2), 1-7','pp 1-2, p 4 Figs 2D and 3D',paper['sha256'])
f.close()
