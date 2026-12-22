"""Fetch Walters W.262 SAP images from the existing TEI inventory. Default checks offline."""
import xml.etree.ElementTree as ET
from archive import Path, ThreadPoolExecutor, csv, get, sys
from PIL import Image
root = Path('../../route-hands/north')
base = Path('originals/amiens')
base.mkdir(exist_ok=True)
url = 'https://www.thedigitalwalters.org/Data/WaltersManuscripts/W262/data/W.262/'
pages = []
for surface in ET.parse(root/'full.xml').iterfind('.//{*}surface'):
    for node in surface.findall('{*}graphic'):
        if not node.get('url','').startswith('sap/'):
            continue
        prior = root/node.get('url')
        p = prior if prior.is_file() else base/Path(node.get('url')).name
        pages.append(('W.262',surface.get('n', ''),p,url+node.get('url'),None))
assert len(pages)==297
def fetch(row):
    saved = list(get(row))
    saved[2]='Walters Art Museum'
    if not saved[6] and '--fetch' not in sys.argv:
        saved[7]='Outside the twelve headings. Full-volume retrieval interrupted after repeated timeouts and insufficient spare space.'
    if saved[6]:
        with Image.open(row[2]) as im:
            assert im.format=='JPEG'
            im.load()
    return saved
with ThreadPoolExecutor(max_workers=4) as pool:
    results=list(pool.map(fetch,pages))
out=Path('amiens.csv')
if '--fetch' in sys.argv or '--inventory' in sys.argv:
    with out.open('w') as f:
        writer=csv.writer(f)
        writer.writerow(('file','original','provider','retrieved_or_attempted_utc','shelfmark','location','sha256','failure'))
        writer.writerows(results)
else:
    old=list(csv.reader(out.open()))[1:]
    assert [r[:3]+r[4:7] for r in results]==[r[:3]+r[4:7] for r in old]
indexed={Path(row[0]).name:row[6] for row in results}
matches=sum(indexed.get(Path(name).name)==h for h,name in (r.split() for r in (root/'SHA256SUMS').read_text().splitlines() if 'sap/' in r))
print('W.262',sum(bool(r[6]) for r in results),'of',len(results),'pages saved.',matches,'of 12 earlier heading pages match the stored hashes.')
print([r for r in results if r[7]][:1])
