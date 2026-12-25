"""Crop unaltered details from ordinary colour photographs. No stroke tracing or retouching."""
import csv, subprocess, hashlib
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parents[3]
def rows(p,sep=','):
    with (root/p).open() as f: yield from csv.DictReader(f, delimiter=sep)
def crop(src, dst, x,y,w,h):
    subprocess.run(['vips','crop',src,dst,str(x),str(y),str(w),str(h)],check=True)
d=out/'details'
d.mkdir(exist_ok=True)
scans={r['order']:r for r in rows('analysis/dictionary/10-review/corpus/sources.csv')}
loc={r['ink']:r for r in rows('analysis/dictionary/10-review/visual/symbols/current/locations.tsv','\t') if r['status']=='folio'}
def check(src,r):
    assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()==r['sha256']
with (out/'folios.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('folio scan inks boxes crop_xywh detail local url institution retrieved restored checked sha256'.split())
    for item in rows('analysis/parallel/folios.csv'):
        n=item['folio']
        if '4' not in n and n not in ['3','5']: continue
        r=scans[item['scan']]
        p=root/r['file']
        check(p,r)
        boxes=[loc[i]['box'] for i in item['ink_ids'].split()]
        l,t,bottomx,bottomy=zip(*(map(int,b.split()) for b in boxes))
        x,y=(min(l)+max(bottomx))//2,(min(t)+max(bottomy))//2
        box=[x-124,y-72,248,144]
        detail=f'details/f{n}.png'
        crop(p,out/detail,*box)
        w.writerow([n,r['order'],item['ink_ids'],' | '.join(boxes),' '.join(map(str,box)),detail,'../../../../'+r['file'],r['yale_original_url'],r['institution'],r['retrieved'],'2026-12-24' if n!='43' else '', '2026-12-24',r['sha256']])
cases=[
('january4',12,335,1263,155,153),('january8',12,335,1740,155,153),('january9',12,335,1900,155,153),
('january',12,290,850,490,1310),('february',13,756,1470,275,192),
('taurus',45,675,1310,575,225),('taurusfull',47,1000,2875,1260,175),
('signorum',45,1200,500,1230,300),('signoshort',47,1020,2305,760,235),
('annos',35,1318,2688,758,151),
('iterum',43,797,3077,1140,166),('years',43,712,2617,1470,718),
('longcon',46,1330,1250,1005,160),('manus',47,1490,3340,1335,170),
('signs',48,300,690,1290,450),('sagittarius',48,315,1395,1355,180),
('shortcon',48,305,3199,1290,366),('heading',149,1140,395,2326,315),
('motus',149,752,2626,2305,351),('fullus',149,760,2654,642,155),('shortus',149,2175,2780,864,165)
]
book={r['path']:r for r in rows(out.parent/'sources.tsv','\t')}
with (out/'vienna.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('folio canvas crop_xywh detail local url institution retrieved version sha256'.split())
    seen=set()
    for name,i,*box in cases:
        r=book[f'originals/c{i:03d}.jpg']
        src=out.parent/r['path']
        if src not in seen: check(src,r)
        seen.add(src)
        detail=f'details/{name}.png'
        crop(src,out/detail,*box)
        w.writerow([str((i-8)//2)+('v' if i%2 else 'r'),i,' '.join(map(str,box)),detail,'../'+r['path'],r['url'],r['institution_or_author'],r['retrieved'],r['version_or_scope'],r['sha256']])
