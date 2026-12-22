"""Lossless native-resolution windows in ordinary Yale files, coordinates from the top left."""
from pathlib import Path
import csv, subprocess, hashlib
from PIL import Image
D=Path(__file__).resolve().parent
windows={
 73:[(460,160,1710,980)],
 72:[(750,300,2340,1190)],
 162:[(2100,810,3040,1630),(3010,120,3920,730)],
 139:[(300,600,1750,1220)],
 53:[(1280,2220,2620,3560)],
 182:[(300,150,1510,1150),(1550,950,2780,1550),(1040,2180,2320,2880),(1900,2430,2710,2980)],
 119:[(260,296,1540,866)],
 178:[(1450,156,2800,1060)],
 7:[(520,1900,1660,2570)],
 175:[(490,90,1300,620),(330,920,1830,1900)],
 179:[(425,615,1470,1255),(1555,1895,2535,2665)],
}
with (D.parents[2]/'index.csv').open() as f:
    files={int(r['order']):r for r in csv.DictReader(f)}
with (D.parents[1]/'grounding/sources.tsv').open() as f:
    sources={int(r['order']):r for r in csv.DictReader(f,delimiter='\t')}
with (D/'windows.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['crop','scan','folio','box','source','url','sha256','institution','retrieval_date'])
    for scan,crops in windows.items():
        r=files[scan]; path=D.parents[2]/r['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
        assert sources[scan]['sha256']==r['sha256']
        with Image.open(path) as im:
            for n,box in enumerate(crops):
                out=str(scan)+'-'+str(n+1)+'.png'
                im.crop(box).save(D/out)
                w.writerow([out,scan,r['yale_label'],' '.join(map(str,box)),'../../../'+r['file'],r['yale_original_url'],r['sha256'],sources[scan]['institution'],sources[scan]['retrieved']])
for p in (94,96):
    subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-singlefile','-png','-scale-to','1570',str(D.parents[1]/'recipe-parallels/roots/originals/florence.pdf'),str(D/f'florence{p}')],check=True)
