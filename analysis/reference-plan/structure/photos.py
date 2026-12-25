"""Lossless rectangular extracts from existing Yale colour files for visual review."""
from pathlib import Path
import csv, subprocess, hashlib, io, os
D=Path(__file__).resolve().parent
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
with open(D.parent/'sources.tsv') as inp:
    sources={int(Path(r['path']).name[:3]):r for r in csv.DictReader(inp,delimiter='\t') if r['path'].endswith('.tif')}
samples=[
 (183,'103r',1180,1730,440,212),
 (196,'111v-a',1074,568,440,212),(196,'111v-b',910,1510,440,212),
 (198,'112v-a',1300,1164,440,212),(198,'112v-b',1134,1842,440,212),
 (197,'112r',55,1710,2420,530),(197,'112r-last',780,1920,1064,200),
 (175,'99r-begin',275,2910,465,300),(175,'99r-end',725,3280,465,300),
 (176,'99v-begin',596,2370,465,300),(176,'99v-end',821,2880,465,300),
 (175,'99r-panel',125,2360,2470,1210),(176,'99v-panel',220,2320,2350,1210)]
(D/'ink').mkdir(exist_ok=True)
data=io.StringIO()
out=csv.writer(data,delimiter='\t',lineterminator='\n')
out.writerow('file x y width height sha256 local_original original_url institution retrieved image_id original_sha256'.split())
checked=set()
for scan,stem,x,y,w,h in samples:
    rec=sources[scan]
    source=(D.parent/rec['path']).resolve()
    if scan not in checked:
        assert rec['sha256']==sha(source)
        checked.add(scan)
    img=D/'ink'/(stem+'.png')
    if not img.exists():
        subprocess.run(['vips','crop',source,img,*map(str,(x,y,w,h))],check=True)
    out.writerow([img.relative_to(D),x,y,w,h,sha(img),os.path.relpath(source,D),rec['url'],
                  rec['institution_or_author'],rec['archive_date'],rec['version_or_image_id'],rec['sha256']])
file=D/'crops.tsv'
if file.exists(): assert file.read_text()==data.getvalue()
else: file.write_text(data.getvalue())
print('Checked',len(checked),'originals and',len(samples),'extracts')
