"""Lossless rectangles cut with libvips. Browser turns and labels them."""
from pathlib import Path
import subprocess as sp,csv,hashlib
d=Path(__file__).resolve().parent
r=d.parents[2]
src={int(x['order']):x for x in csv.DictReader(open(r/'analysis/dictionary/10-review/corpus/sources.csv'))}
regions=[
 ('next7',95,482,665,465,118),('next8',95,1478,720,567,121),('row7',95,489,640,240,133),('near',132,800,986,322,315),('herb',95,1478,723,410,124),('preface',119,723,2478,290,142),('pool',154,1397,2232,266,138),('vessel',178,2300,2757,408,128),
 ('middle',121,399,1835,322,151),('below',132,1082,774,320,290),('above',132,911,512,320,290),('side',132,2380,1810,260,276),
 ('detached',133,1554,550,360,300),('west',121,435,2110,410,390),('nw',121,433,1332,430,374),('virgo',131,3976,2239,520,450),
 ('se',121,1525,2202,460,482),('band',133,733,1081,418,358),('bull',130,1464,362,414,358),
 ('vessel-context',178,1380,1945,1940,1310),('preface-context',119,152,1880,1950,1170),('pool-context',154,647,1844,1780,960),('herb-context',95,485,324,2130,992),
 ('wheel',121,120,745,2330,2330),('scales',132,296,316,2656,2710),('animal',133,80,252,2380,2700),('virgin',131,3420,461,2220,2692),('taurus',130,488,250,1840,2120),
 ('late1',205,1714,1584,415,130),('late2',194,1768,373,445,149),('late3',197,1006,2767,444,148)]
ph=d/'ink';ph.mkdir(exist_ok=True)
with (d/'regions.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['name','scan','x','y','width','height','output'])
 for name,s,x,y,width,height in regions:
    a=src[s];path=r/a['file'];dest=ph/(name+('.jpg' if width>650 else '.png'))
    assert x+width<=int(a['width']) and y+height<=int(a['height']),[name,a]
    sp.run(['vips','crop',str(path),str(dest)+('[Q=87]' if width>650 else ''),*map(str,(x,y,width,height))],check=True)
    w.writerow([name,s,x,y,width,height,str(dest.relative_to(d))])
with (d/'photos.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=[*src[3],'restored'],delimiter='\t',lineterminator='\n')
    w.writeheader()
    for s in sorted({s for _,s,*_ in regions}|{136,162,176,175,92,127,128,129,134}):
        a=src[s]
        with open(r/a['file'],'rb') as file:assert hashlib.file_digest(file,'sha256').hexdigest()==a['sha256']
        w.writerow(dict(a,restored='2026-12-24' if s==178 else ''))
