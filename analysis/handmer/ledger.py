"""Verify published files and generate a manifest. No network or extraction."""
import csv
import hashlib
import json
import os
from pathlib import Path
import tarfile
from PIL import Image

D = Path(__file__).resolve().parent
O = D / 'originals'
R = O / 'repo'
PUBLIC = R / 'site/public/voynich'
PROJECT = D.parent.parent
WEB = 'https://science.caseyhandmer.com/voynich/'
OWNER = 'Casey Handmer and contributors'
REPO = 'CHandmer/voynich-attempts'
REV = 'a58357f16f42ac365651359c89eae992ffb601df'
DATE = '2026-12-21'
POST = 'https://x.com/CJHandmer/status/2134946519182893520'
rows = []


def add(path, url, note='', rev=REV, author=OWNER, date=DATE, check=None):
    raw = path.read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    if check:
        assert check == h, path
    rows.append([os.path.relpath(path,D),url,author,date,rev,len(raw),h,note])


commit = json.loads((O/'commit.json').read_bytes())
tree = json.loads((O/'tree.json').read_bytes())
assert commit['sha']==REV and tree['sha']==commit['commit']['tree']['sha'] and not tree['truncated']
blobs = {e['path']:e for e in tree['tree'] if e['type']=='blob'}
assert {str(f.relative_to(R)) for f in R.rglob('*') if f.is_file()}==set(blobs)
with tarfile.open(O/'voynich-attempts.tar.gz') as archive:
    count = 0
    for m in archive:
        if not m.isfile():
            continue
        name = m.name.split('/',1)[1]
        data = archive.extractfile(m).read()
        assert (R/name).read_bytes()==data
        sha = hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
        assert sha == blobs[name]['sha'], name
        add(R/name, f'https://github.com/{REPO}/blob/{REV}/{name}', 'Git blob '+sha)
        count += 1
assert count==len(blobs)
add(O/'commit.json',f'https://api.github.com/repos/{REPO}/commits/HEAD',commit['commit']['message'])
add(O/'tree.json',f'https://api.github.com/repos/{REPO}/git/trees/{tree["sha"]}?recursive=1')
add(O/'voynich-attempts.tar.gz',f'https://codeload.github.com/{REPO}/tar.gz/{REV}',f'{count} tracked files')
add(O/'post.json',POST,'Via '+POST.replace('x.com/','api.fxtwitter.com/')+' on 21 Dec. Native X unavailable. No media attached.',
    '2134946519182893520','Casey Handmer (@CJHandmer) via FxTwitter')
ctx = {i['img']:i for i in json.loads((PUBLIC/'data/context.json').read_bytes())['items']}
# Reuse GitHub assets that the live HTML requests. No changes inside the Git tree.
for prefix in ('','data'):
    for path in (PUBLIC/prefix).iterdir():
        dest = O / prefix / path.name
        if not dest.exists():
            dest.symlink_to(os.path.relpath(path,dest.parent))
for f in sorted(PUBLIC.rglob('*')):
    if not f.is_file():
        continue
    rel = f.relative_to(PUBLIC)
    dest = O / rel
    assert dest.read_bytes()==f.read_bytes(), rel
    if not dest.samefile(f):
        add(dest,WEB+('' if str(rel)=='index.html' else str(rel)),'Live file, identical to GitHub snapshot')
for name,item in sorted(ctx.items()):
    add(O/name,WEB+name,item['title']+' | '+item['src']+' | '+item['lic'],'site on '+DATE)
for kind in ['pages','thumbs']:
    for i in range(213):
        name=f'img/{kind}/{i:03d}.jpg'
        add(O/name,WEB+name,'Zero-based canvas '+str(i),'site on '+DATE,'Yale University Library via Casey Handmer')
for f in O.rglob('*'):
    if f.suffix.lower() in {'.png','.jpg','.webp','.jpeg'}:
        with Image.open(f) as im:
            im.verify()
assert {str(x.relative_to(D)) for x in O.rglob('*') if x.is_file() and not x.is_symlink()} == {r[0] for r in rows}
add(PROJECT/'handoff/sources/ZL3b-n.txt','https://www.voynich.nu/data/ZL3b-n.txt',
    'Existing copy. Date of first retrieval unknown. See analysis/malia/sources.csv.',
    'ZL 3b 2025-05-13','René Zandbergen and Gabriel Landini','local 2026-12-17',
    'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc')
with (D.parent/'bouchard-overlap/sources.csv').open() as f:
    for r in csv.DictReader(f):
        if r['local_path'].endswith(('2026-11-18-noms-dans-une-phrase/RAPPORT.md','2026-12-15-encre-seule/METHODS.md')):
            add(D.parent/'bouchard-overlap'/r['local_path'], r['original_url'], 'Existing local copy',r['commit'],
                r['publisher'],r['retrieval_date'],r['sha256'])
with (D/'witnesses.tsv').open() as f:
    scans = {int(r['scan']) for r in csv.DictReader(f,delimiter='\t')}|{4,96,127,128,136,137,145,180,181,183}
with (D/'crossings.tsv').open() as f:
    scans.update(int(r['scan']) for r in csv.DictReader(f,delimiter='\t'))
with (D.parent/'grounding/sources.tsv').open() as f:
    for r in csv.DictReader(f,delimiter='\t'):
        if int(r['order']) in scans:
            add(D.parent/'grounding'/r['file'],r['yale_original_url'],
                'Existing local copy. Date from analysis/grounding/sources.tsv. '+r['status'],
                'Yale '+r['image_id'],r['institution'],r['retrieved'],r['sha256'])
            scans.remove(int(r['order']))
assert not scans, scans
with (D/'sources.tsv').open('w',newline='') as f:
    t=csv.writer(f,delimiter='\t',lineterminator='\n')
    t.writerow('path url author retrieved version bytes sha256 note'.split())
    t.writerows(sorted(rows))
print(len(rows),'records,',count,'verified Git blobs')
