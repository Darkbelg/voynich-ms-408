"""Write the original-file inventory on request, otherwise verify offline."""
import csv, hashlib, re, sys, os
from pathlib import Path
from PIL import Image
import fetch

os.chdir(Path(__file__).parent)
def checksum(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

date = "2026-12-21"
vat = "Biblioteca Apostolica Vaticana"
pal = "David Juste, Ptolemaeus Arabus et Latinus, Bavarian Academy of Sciences and Humanities"
rows = []
def record(path, uri, author, version, retrieved=date):
    rows.append([str(path),uri,author,retrieved,version,checksum(path)])

record("originals/pal.pdf","https://ptolemaeus.badw.de/files/PAL-Studies_3%2C2.pdf",pal,"Latin Ptolemaic Writings on Astronomy and Astrology up to AD 1700, vol. 2, Brepols 2025, DOI 10.1484/M.PALS-EB.5.134639")
for page in sorted(Path("originals/pal").glob("*.html")):
    html=page.read_text()
    title=re.search("<title>PAL: (.+?)</title>",html).group(1)
    version=re.search('<time datetime="(.*?)"',html).group(1)
    assert '<img' not in html.split('<article')[1].split('</article>')[0]
    record(page,"https://ptolemaeus.badw.de/ms/"+page.stem,pal,title+", updated "+version)
record("originals/vat4087.json","https://digi.vatlib.it/iiif/MSS_Vat.lat.4087/manifest.json",vat,"IIIF v2, Vat. lat. 4087, 246 canvases")
assert len(fetch.canvases)==246
for i,c in enumerate(fetch.canvases,1):
    p=fetch.file(i).relative_to(Path.cwd())
    with Image.open(p) as pic:
        assert pic.size==(c['width'],c['height']) and pic.format=='JPEG'
        pic.load()
    record(p,fetch.url(c),vat,"Vat. lat. 4087, canvas %s, %s, %s × %s"%(i,c['label'],c['width'],c['height']))
assert len({r[-1] for r in rows[-246:]})==246
record('originals/vat4082-0454.jpg','https://digi.vatlib.it/iiifimage/MSS_Vat.lat.4082/Vat.lat.4082_0454_fa_0221v.jp2/full/full/0/default.jpg',vat,"Vat. lat. 4082, canvas 454, f. 221v, 2101 × 2752")
with Path('../../foldout-corner/region/sources.csv').open() as fp:
    r=next(r for r in csv.DictReader(fp) if r['local_path']=='originals/222v.jpg')
    record('../../foldout-corner/region/'+r['local_path'],r['original_url'],r['author_or_institution'],r['version'],r['retrieved_UTC'])
    assert rows[-1][-1]==r['sha256']
assert {str(f) for f in Path("originals").rglob("*") if f.is_file()}=={r[0] for r in rows if r[0].startswith("originals/")}
rows.insert(0,['path','url','institution','retrieved','version','sha256'])
if '--write' in sys.argv:
    with open('sources.tsv','w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
else:
    with open('sources.tsv') as f: assert rows==list(csv.reader(f,delimiter='\t'))
    for dest in re.findall(r'\]\(([^)]+)\)',Path('findings.md').read_text()):
        if not dest.startswith('https://'): assert Path(dest.split('#')[0]).exists(),dest
print('Verified',len(rows)-1,'files, including all 246 canvases at manifest dimensions.')
