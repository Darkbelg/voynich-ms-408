"""Refresh the source register from the archived downloads. No network access."""
from pathlib import Path
import csv, json, hashlib
P=Path('originals')
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(filename):return json.loads((P/filename).read_bytes())
rows=[]
def record(p,url,by,version,note='',date='2026-12-20',checksum=''):
    p=Path(p)
    digest=sha(p)
    if checksum: assert digest==checksum,(p,checksum,digest)
    rows.append([str(p),url,by,date,version,digest,note])
post=get('post.json')['tweet']
author='Denis Shiryaev'
assert post['id']=='2131465873613345008'
media=post['media']['all'][0]
record(P/'post.html',post['url'],'X',post['id'],'Public X page shell. Post text and media are in the next two records.')
record(P/'post.json',post['url'].replace('x.com/','api.fxtwitter.com/'),author+' via FxTwitter',post['id'])
record(P/'post.mp4',media['url'],author+' via X',media['id'],'Complete public 1080p rendition')
record(P/'poster.jpg',media['thumbnail_url'],author+' via X',media['id'])
for name,slug in [('thread','status/'+post['id']),('media','media')]:
    record(P/f'voynich-denis-{name}.html','https://www.teapawt.org/literallydenis/'+slug,'Teapawt',slug,'Discovery snapshot only. No dependency on site scripts, profile pictures or unrelated timeline attachments.')
later=get('later.json')['tweet']
record(P/'later.json',later['url'].replace('x.com/','api.fxtwitter.com/'),author+' via FxTwitter',later['id'],'Next post checked and excluded. Different subject.')
record(P/'later.jpg',later['media']['all'][0]['url'],author+' via X',later['id'])
api='https://api.github.com/'
repo='DenisSergeevitch/voynich-research'
profile=api+'users/DenisSergeevitch'
record(P/'profile.json',profile,author+' via GitHub','public profile')
record(P/'voynich-denis-gh.json',profile+'/repos?sort=updated&per_page=100',author+' via GitHub','repository list')
base=api+'repos/'+repo+'/'
branches={r['name']:r['commit']['sha'] for r in get('branches.json')}
record(P/'branches.json',base+'branches',author+' via GitHub',branches['main'])
record(P/'commits.json',base+'commits?per_page=10',author+' via GitHub',branches['main'])
for name,branch in [('docs','docs/naibbe-et-copie'),('data','donnees/comparaisons-2026-12')]:
    version=branches[branch]
    record(P/(name+'.json'),base+'commits/'+version,author+' via GitHub',version)
    diff='compare-'+version+'.json'
    record(P/diff,base+'compare/'+branches['main']+'...'+version,author+' via GitHub',version)
    items=get(diff)['files']
    assert len(items)==(2 if name=='docs' else 19)
    for it in items:
        path=it['filename']
        p=P/'fork'/path
        d=p.read_bytes()
        assert hashlib.sha1(b'blob %d\0'%len(d)+d).hexdigest()==it['sha']
        record(p,'https://raw.githubusercontent.com/'+repo+'/'+version+'/'+path,author+' via GitHub',version,branch+' Git blob '+it['sha'])
for r in csv.DictReader(open('../decipherment-review/01-attempts/generation/sources.csv')):
    if r['source'].endswith(('timm.md','timm.tar.gz')):
        tar=r['source'].endswith('.gz')
        path=P/'timm.tar.gz' if tar else Path('../decipherment-review/01-attempts')/r['source']
        record(path,r['url'],r['author'],r['version'],r['gaps'],'2026-12-20' if tar else r['retrieved'],r['sha256'])
for r in csv.DictReader(open('../bouchard-overlap/sources.csv')):
    if r['local_path'].startswith(('originals/research/2026-12-16-repertoire/','originals/research/2026-12-15-atelier-de-copie/')):
        path=Path('../bouchard-overlap')/r['local_path']
        record(path,r['original_url'],r['publisher'],r['commit'],'Prior archive',r['retrieval_date'],r['sha256'])
for r in csv.DictReader(open('../grounding/sources.tsv'),delimiter='\t'):
    if int(r['order']) in [170,193,194,198,200,203,204]:
        record(r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['yale_label'],r['retrieved'],r['sha256'])
assert all(str(p) in {x[0] for x in rows} for p in P.rglob('*') if p.is_file())
with open('sources.tsv','w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow(['local_path','original_url','author_or_institution','retrieved','version_or_id','sha256','note'])
    w.writerows(rows)
print('Verified',len(rows),'source objects.')

