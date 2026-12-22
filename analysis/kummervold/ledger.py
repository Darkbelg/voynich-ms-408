"""Rebuild source index from offline archives with their recorded retrieval dates."""
import csv, json, hashlib, re
from pathlib import Path
from urllib.parse import urlparse
from ink import SCANS
from check import HERE as H
O=H/'originals'
log=[]
def add(file,url,author,version,note='',date='2026-12-21',expected=None):
    f=H/file
    digest=hashlib.sha256(f.read_bytes()).hexdigest()
    assert expected is None or expected==digest,f
    log.append([file,url,author,date,version,digest,f.stat().st_size,note])
user='Per E. Kummervold'
first='2131424437769781710'
link='https://x.com/peregil/status/'+first
add('originals/post.html',link+'?s=19','X',first,'Public page shell only. Text in JSON.')
add('originals/thread.html','https://www.teapawt.org/peregil/status/'+first,'Teapawt',first,'Thread discovery snapshot. All four substantive images below. Interface and avatars omitted.')
prev=None
for i,f in enumerate(sorted(O.glob('2*.json')),1):
    t=json.loads(f.read_text())['tweet']
    assert t['replying_to_status']==prev
    prev=t['id']
    add('originals/'+f.name,t['url'],user,t['id'],f"Post {i}/4. {t['created_at']}. Via https://api.fxtwitter.com/peregil/status/{t['id']}")
    pic,=t['media']['photos']
    add('originals/'+urlparse(pic['url']).path.split('/')[-1],pic['url'],user,pic['id'],f'Post {i}/4, original attachment')
assert prev=='2131424446883758414'
add('originals/arxiv.html','https://arxiv.org/abs/2612.17262','arXiv / '+user,'2612.17262v1','Submission history. Site navigation assets omitted.')
add('originals/2612.17262.pdf','https://arxiv.org/pdf/2612.17262',user,'arXiv v1, article v1.2, 2026-12-10','All 40 pages. https://arxiv.org/src/2612.17262 returned the identical PDF.')
for f in sorted((O/'voynich.nu').rglob('*')):
    if not f.is_file():continue
    name=f.relative_to(O/'voynich.nu').as_posix()
    owner='René Zandbergen / voynich.nu'
    version,note='2026-12-21 snapshot','Page or supporting asset'
    if f.name=='RF1b.txt':version,note='RF1b STA1 IVTFF 2.0','Reference transliteration derived from ZL and GC'
    if f.name=='GC2a-n.txt':
        owner='Glen Claston / René Zandbergen'
        version,note='GC 2a 2025-06-25','v101 IVTFF 2.0'
    if f.name=='LSI_ivtff_0d.txt':
        owner='Gabriel Landini, Jorge Stolfi and contributors / René Zandbergen'
        version,note='LSI 0d beta, IVTFF 1.5','Interlinear archive. See header for witnesses.'
    if f.name=='STA1_def.pdf':version,note='STA1 v1.03 2025-09-13','B family, p. 3'
    if f.name.endswith('.woff'):owner='Noto project via voynich.nu'
    add('originals/voynich.nu/'+name,'https://www.voynich.nu/'+name,owner,version,note)
for r in csv.DictReader((H.parent/'bouchard-overlap/sources.csv').open()):
    if r['local_path'].endswith(('2026-12-13-retour-au-repere/METHODS.md','61-sensibilite-et-traits.md','2026-11-18-dam-en-fin-de-ligne/RAPPORT.md','2026-11-18-renvois-entre-plantes/traversee/RAPPORT.md')):
        add('../bouchard-overlap/'+r['local_path'],r['original_url'],r['publisher'],r['commit'],'Existing project snapshot',r['retrieval_date'],r['sha256'])
for r in csv.DictReader((H.parent/'grounding/sources.tsv').open(),delimiter='\t'):
    if int(r['order']) in SCANS+[51]:
        add(r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['yale_label']+' colour TIFF. Existing archive. Date as recorded in grounding/sources.tsv. '+r['status'],r['retrieved'],r['sha256'])
assert set(str(f.relative_to(H)) for f in O.rglob('*') if f.is_file())=={r[0] for r in log if r[0].startswith('originals/')}
with (H/'sources.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['local_path','original_url','author_institution','retrieved','version_or_id','sha256','bytes','notes'])
    w.writerows(log)
files=['../grounding/display.cjs', '../parallel/lines/map.js', '../parallel/viewer.js', '../parallel/book.js','../parallel/parts.js',
       '../../index.csv','../grounding/sources.tsv','../bouchard-overlap/sources.csv','../sentences/README.md','../parallel/lines/README.md']
files+=[f'../parallel/data/{n:03}.js' for n in SCANS+[51]]
files+=['../dictionary/10-review/visual/reader-guide/'+p for p in ['key.png','variants.png','definitions.tsv']]
(H/'inputs.sha256').write_text(''.join(hashlib.sha256((H/p).read_bytes()).hexdigest()+'  '+p+'\n' for p in files))
