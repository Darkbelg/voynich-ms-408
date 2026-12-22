"""Reproduce the two photographic contexts and details from ordinary Yale scans."""
from pathlib import Path
import csv
import hashlib
import subprocess as sp

dest = Path(__file__).resolve().parent
root = dest.parents[2]
with (root/'index.csv').open() as f:
    rows = {int(r['order']): r for r in csv.DictReader(f)}
def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
windows = [
    ('r-sheet',178,0,0,7486,3715,.21),
    ('r-context',178,2200,440,4620,2290,.62),
    ('r-area',178,3120,1000,3880,1810,1.3),
    ('v-row',179,0,0,2698,1170,.65),
    ('v-ink',179,818,121,1098,291,4),
    ('v-left',179,470,65,1360,570,1.3),
    ('v-centre',179,1185,120,1990,360,1.7),
    ('v-right',179,1980,70,2500,530,1.7),
    ('v-low',179,810,620,1940,985,1.2),
    ('r-lines',178,3140,1680,4160,2070,1.5),
    ('r-between',178,3220,1125,3760,1470,2),
    ('v-detail',179,838,138,1083,290,7),
    ('v-compare-a',179,1250,120,1440,310,3),
    ('v-compare-b',179,1750,118,1938,311,3),
    ('r-detail',178,3180,1744,3740,1926,2.8),
    ('v-after',179,1140,115,1429,331,4),
    ('v-after-c',179,1835,210,1945,320,5),
    ('v-both',179,200,60,2500,1990,.63),
]
with (dest/'windows.tsv').open('w') as f:
    w = csv.writer(f, delimiter='\t',lineterminator='\n')
    w.writerow(['view','scan','x0','y0','x1','y1','scale','outputsha256','inputsha256'])
    for name,i,x,y,x1,y1,s in windows:
        source = root/rows[i]['file']
        assert checksum(source) == rows[i]['sha256']
        target = dest/(name+'.png')
        temp = dest/(name+'-base.png')
        sp.run(['vips','crop',source,temp,str(x),str(y),str(x1-x),str(y1-y)],check=True)
        sp.run(['vips','resize',temp,target,str(s)] + (['--kernel','nearest'] if name=='v-detail' else []),check=True)
        temp.unlink()
        w.writerow([target.name,i,x,y,x1,y1,s,checksum(target),rows[i]['sha256']])
