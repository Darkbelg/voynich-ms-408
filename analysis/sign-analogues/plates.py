"""Lay out unretouched rectangular excerpts from preserved photographs and printed plates."""
from pathlib import Path
import csv, subprocess, hashlib, html
from spacing import rows
root=Path(__file__).parent
out=root/'details'
out.mkdir(exist_ok=True)
yale={}
with (root.parent/'dictionary/10-review/corpus/sources.csv').open() as f:
    for s in csv.DictReader(f):
        if int(s['order']) in {36,74,85,127,130,131,183}:
            yale[s['yale_label']]='../../'+s['file']
            assert hashlib.sha256((root/'../../'/s['file']).read_bytes()).hexdigest()==s['sha256']
with (root/'sources.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['file','url','institution_or_author','version','retrieved','sha256'])
    for k,file in yale.items():
        w.writerow([file,'https://collections.library.yale.edu/download/tiff/'+file.split('_')[-1].split('.')[0],
                    'Yale University Library, Beinecke MS 408',k+' ordinary colour TIFF','2026-12-23 (verified)',
                    hashlib.sha256((root/file).read_bytes()).hexdigest()])
    w.writerow(['originals/saxl-826.pdf','https://www.thesaxlproject.com/assets/Uploads/MSS-descriptions-Sufi-latinus-Munich-826-6-Jan-2025.pdf?download=1',
                'The Saxl Project','Munich Clm 826, 6 January 2025, pp. 1 and 6','2026-12-23',hashlib.sha256((root/'originals/saxl-826.pdf').read_bytes()).hexdigest()])
a,b=yale['37v'],yale['103r']
c='numbers/originals/c013.jpg'
d='numbers/originals/c012.jpg'
e='prague/details/plate-11.png'
f='astral/originals/clm0207.jpg'
g='imperial/originals/bsb00009144_00329.jpg'
h='characters/originals/clm826/00006.jpg'
photos={}
def crop(key,file,x,y,w,z,title):
    path=out/(key+'.png')
    if not path.exists() or path.stat().st_mtime < max(Path(__file__).stat().st_mtime,(root/file).stat().st_mtime):
        subprocess.run(['vips','crop',root/file,path,*map(str,(x,y,w,z))],check=True)
    photos[key]=(file,x,y,w,z,title)
for n,(name,file,height,x,y,depth,_) in enumerate(rows):
    crop('space'+str(n),file,x,y,24*height,depth,name)
crop('pair',a,814,1901,110,101,'f37v  ·  74018003')
crop('sigil',h,4205,1630,450,453,'Prague  ·  Clm 826, f1v')
crop('pairline',a,715,1723,770,521,'f37v  ·  rows 16–20')
crop('zodiac',h,3030,860,2190,1880,'Clm 826  ·  upper right of wheel')
crop('trio',a,1422,594,148,103,'f37v  ·  74001013–16')
crop('48',c,888,1505,128,124,'Vienna  ·  48, f2v')
crop('9',d,356,1915,98,118,'Vienna  ·  9, f2r')
crop('row1',a,1060,521,700,236,'f37v  ·  rows 1–2')
crop('two',c,505,1180,538,510,'Vienna  ·  58 above 48')
crop('reversed',yale['18v'],2195,615,435,300,'f18v  ·  132021–23 in the middle')
crop('forward',yale['43r'],1205,363,437,268,'f43r  ·  85002034–36, middle row')
crop('short',e,127,169,121,39,'1419  ·  shortened endings')
crop('long',e,456,167,155,37,'1419  ·  full endings')
crop('latin',e,63,96,577,181,'Mk 102, f51r  ·  line 8 across the middle')
crop('tails',b,705,375,136,82,'f103r  ·  183004012–16')
crop('four',b,497,308,706,215,'f103r  ·  four forms across row 4')
crop('cross',a,1166,531,145,124,'f37v  ·  74001008–09')
crop('ff',g,1919,1171,108,97,'Innsbruck  ·  double f')
crop('fff',g,1790,1070,560,255,'Innsbruck  ·  three double f pairs')
crop('leo',f,1499,975,120,207,'Regensburg  ·  two Leo signs')
crop('astro',f,1425,485,430,924,'Clm 14504, f102r  ·  red column')
crop('close',b,772,381,74,75,'f103r  ·  183004015–16')
crop('g1',b,534,387,69,69,'f103r  ·  183004006–07')
crop('et','astral/originals/clm0009.jpg',1275,1048,129,86,'Calendar  ·  crossed et')
crop('single',b,700,366,115,75,'f103r  ·  183004013')
crop('music','music/originals/hymnal.jpg',343,145,97,103,'Jistebnice  ·  two notes')
crop('stems',a,1164,1959,118,92,'f37v  ·  74018009')
crop('czech','other/originals/253r.jpg',235,94,59,46,'Prague  ·  Emmaus Bible')
crop('signet','signa/originals/gattungen_notar_5.jpg',347,121,166,158,'Konstanz  ·  signet and initial')
crop('monks','monastic/details/norman.png',1460,0,320,332,'Normandy  ·  two ways of writing 40')
crop('dose','medical/originals/ljs463-view147.jpg',496,780,202,108,'Buchau  ·  count and lot')
crop('slants',a,1001,1928,375,151,'f37v  ·  repeated slants and returns')
with (root/'excerpts.tsv').open('w',newline='') as file:
    writer=csv.writer(file,delimiter='\t',lineterminator='\n')
    writer.writerow('detail source x y width height label'.split())
    for k,r in photos.items(): writer.writerow(['details/'+k+'.png',*r])
