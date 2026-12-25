"""Verify the ordinary Yale originals and extract unmarked details at native scale."""
from pathlib import Path
import csv, hashlib, subprocess, tempfile

here = Path(__file__).resolve().parent
restored = {15,20,39,66,78,80,88,113,173}
scans = restored | {67,81,90,91,163,164,169,175,176,177,181,182,185,188,199,204}
crops = [
    ('90r2',164,6070,1810,1560,530), ('102v1',182,1250,2400,1200,425),
    ('102v2',181,1200,2180,600,395), ('105v',188,1280,1420,660,415),
    ('fork',175,500,990,650,512), ('44-ink',88,1330,720,740,390),
    ('44-root',88,1050,2380,1450,1150), ('96r',173,830,140,640,425),
    ('89v2',163,2900,850,650,435), ('99r-top',175,1600,694,650,350),
    ('99r-low',175,565,1930,625,420), ('233',181,2090,1410,785,970),
    ('90-root',164,5540,1600,2080,2080), ('41-root',81,885,2570,1020,1050),
]
with (here/'../../shared/sources.tsv').open() as f:
    rows = {int(r['scan']):r for r in csv.DictReader(f,delimiter='\t') if int(r['scan']) in scans}
assert set(rows)==scans
for scan,r in rows.items():
    r['local'] = '../'+r['local']
    if scan in restored:
        r['retrieved'] = '2026-12-25'
    with (here/r['local']).open('rb') as src:
        sha = hashlib.sha256()
        for block in iter(lambda:src.read(1024*1024),b''):
            sha.update(block)
    assert sha.hexdigest()==r['sha256'], scan
with (here/'sources.tsv').open('w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(r), delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(rows.values())
for name,scan,x,y,width,height in crops:
    file = here/rows[scan]['local']
    dest = here/(name+'.png')
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)/'extract.png' if name.endswith('-root') else dest
        subprocess.run(['vips','crop',file,tmp,*map(str,(x,y,width,height))],check=True)
        if tmp!=dest:
            subprocess.run(['vips','thumbnail',tmp,dest,'640'],check=True)
