"""Rectangles in ordinary colour TIFFs. The browser adds keys on a separate layer."""
from pathlib import Path
import subprocess as sp,csv,hashlib
d=Path(__file__).resolve().parent
r=d.parents[2]
src={int(x['order']):x for x in csv.DictReader(open(r/'analysis/dictionary/10-review/corpus/sources.csv'))}
regions=[('row',136,520,1260,1900,460),
 ('stream',136,1040,1120,1090,760),('line',136,760,483,1020,390),
 ('short',136,1470,1360,360,340),('shortrow',136,1488,1420,335,200),
 ('prose',136,954,607,602,126),
 ('a',136,1518,1441,120,120),('b',136,1499,1530,136,90),('c',136,1659,1463,126,101),
 ('aa',136,958,604,176,112),('bb',136,1124,634,198,100),('cc',136,1335,632,207,108),
 ('parallel-136',136,956,597,594,148),('parallel-137',137,1100,2302,594,148),('parallel-195',195,1332,2312,594,148),
 ('comparison-137',137,550,2070,1640,620),('comparison-195',195,810,2060,1460,610),
 ('row78',135,1280,3025,620,240),('detail78',135,1396,3099,354,113),
 ('cross1',110,1470,2580,363,262),('cross2',110,713,2650,419,251),('cross3',32,480,1279,465,270)]
ph=d/'ink';ph.mkdir(exist_ok=True)
with (d/'regions.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['name','scan','x','y','width','height','output'])
 for name,s,x,y,width,height in regions:
    a=src[s];path=r/a['file'];dest=(d if name in ('stream','line') else ph)/(name+'.png')
    sp.run(['vips','crop',str(path),str(dest),*map(str,(x,y,width,height))],check=True)
    w.writerow([name,s,x,y,width,height,str(dest.relative_to(d))])
with (d/'photos.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=[*src[3],'restored'],delimiter='\t',lineterminator='\n')
    w.writeheader()
    for s in sorted({s for _,s,*_ in regions}|{23,27,35,38,44,62,67,68,79,90,91,92,97,111,140,203}):
        a=src[s]
        with open(r/a['file'],'rb') as file:assert hashlib.file_digest(file,'sha256').hexdigest()==a['sha256']
        w.writerow(dict(a,restored='2026-12-24' if s in [23,32,35,38,90,92,110,111] else ''))
