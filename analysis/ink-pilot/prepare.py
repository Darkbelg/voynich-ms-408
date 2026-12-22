"""Reproduce the 20 pilot windows. Keep the eight reserve scans unopened by readers."""
from pathlib import Path
from datetime import datetime
import hashlib, csv
from PIL import Image

here = Path(__file__).resolve().parent
root = here.parents[1]
windows = [
    ("A1", "6v", 480, 390, 1620, 854),
    ("A2", "67r1", 350, 345, 1730, 850),
    ("A3", "78v", 920, 310, 2170, 722),
    ("A4", "108r", 310, 840, 1510, 1230),
    ("B1", "21r", 295, 636, 1510, 1050),
    ("B2", "71r", 570, 475, 2060, 1300),
    ("B3", "100v", 795, 2130, 2310, 2870),
    ("B4", "114v", 545, 1590, 1855, 1980),
    ("C1", "37v", 720, 520, 1730, 1010),
    ("C2", "68v3", 1070, 590, 2730, 1350),
    ("C3", "83r", 450, 740, 1660, 1140),
    ("C4", "99r", 370, 705, 1760, 1200),
    ("D1", "52r", 318, 400, 1650, 850),
    ("D2", "73v", 820, 510, 2110, 1380),
    ("D3", "102v2", 725, 1000, 2120, 1620),
    ("D4", "111v", 640, 2250, 1960, 2670),
    ("E1", "85v2", 1130, 600, 2630, 1440),
    ("E2", "76r", 360, 1770, 1630, 2180),
    ("E3", "58v", 900, 390, 2220, 800),
    ("E4", "116v", 445, 188, 2190, 685),
]
reserve = [
    ("R1", "29r"),
    ("R2", "82v"),
    ("R3", "69r"),
    ("R4", "115r"),
    ("R5", "72v3"),
    ("R6", "87r"),
    ("R7", "101v2"),
    ("R8", "107v"),
]

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hashlib.sha256(f.read()).hexdigest()

with (root/'index.csv').open() as f:
    scans = {item['order']: item for item in csv.DictReader(f)}
with (root/'inventory/panels.csv').open() as f:
    panels = {item['panel']: item for item in csv.DictReader(f)}
assert len({panels[v[1]]['scan'] for v in windows+reserve})==28
header = ['id','folio_or_panel','scan','source','url','institution','yale_id','local_copy_date','sha256','panel_x0','panel_y0','panel_x1','panel_y1']
with (here/'pilot.csv').open('w',newline='') as pilots, (here/'reserve.csv').open('w',newline='') as reserves:
    wp,wr = csv.writer(pilots),csv.writer(reserves)
    wp.writerow(header+['x0','y0','x1','y1','crop_x0','crop_y0','crop_x1','crop_y1','context','context_sha256','overview','overview_sha256'])
    wr.writerow(header)
    for code,folio,*coords in windows+reserve:
        p = panels[folio]
        s = scans[p['scan']]
        box = [int(p[t]) for t in ['left','top','right','bottom']]
        file = root/s['file']
        assert file.is_file() and sha(file)==s['sha256'], file
        row=[code,folio,p['scan'],'../../'+s['file'],s['yale_original_url'],'Yale University Library, Beinecke MS 408',s['image_id'],datetime.fromtimestamp(file.stat().st_mtime).date().isoformat(),s['sha256'],*box]
        if not coords:
            wr.writerow(row)
            continue
        x,y,a,b=coords
        assert box[0]<=x<a<=box[2] and box[1]<=y<b<=box[3]
        crop=[max(0,x-214), max(0,y-180), min(int(s['width']),a+214), min(int(s['height']),b+180)]
        detail=here/'passages'/(code+'.png')
        overview=here/'passages'/(code+'-page.jpg')
        with Image.open(file) as im:
            assert im.size==(int(s['width']),int(s['height']))
            im.crop(crop).save(detail)
            page=im.crop(box)
            page.thumbnail((1050,1260))
            page.convert('RGB').save(overview,quality=93)
        wp.writerow(row+coords+crop+[str(detail.relative_to(here)),sha(detail),str(overview.relative_to(here)),sha(overview)])
print('Verified all 28 Yale checksums. Wrote 20 unmarked context crops with page views and indexed 8 separate reserve pages.')
