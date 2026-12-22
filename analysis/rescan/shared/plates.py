"""Lossless reference details for the comparison. Preserve the source TIFFs."""
from pathlib import Path
import csv, hashlib
from PIL import Image
here=Path(__file__).resolve().parent
root=here.parents[2]
index={int(r['order']):r for r in csv.DictReader(open(root/'index.csv'))}
def detail(n,name,coords):
    r=index[n]
    src=root/r['file']
    assert hashlib.sha256(src.read_bytes()).hexdigest()==r['sha256']
    with Image.open(src) as im:
        im.crop(coords).save(here/(name+'.png'))
    print(name,n,coords)
if __name__=='__main__':
    detail(7,'3r',(747,2080,1477,2300))
    detail(180,'102r1',(3755,1765,4485,1985))
    detail(7,'3r-context',(207,1480,2312,2611))
    detail(180,'102r1-context',(2840,875,5320,2740))
    detail(178,'label132',(1590,575,1970,775))
    detail(178,'plant132',(1215,60,2075,916))
    detail(7,'last3r',(959,2380,1339,2580))
    detail(12,'5v',(1410,581,1790,781))
    detail(203,'115r',(775,3026,1155,3226))
    detail(178,'label140',(908,2090,1288,2290))
    detail(88,'44v',(2005,648,2385,848))
    detail(167,'93r',(646,1087,1026,1287))
    detail(60,'30v',(1235,1214,1615,1414))
    detail(123,'68r2',(2689,1567,3069,1767))
    detail(126,'69v',(1094,1750,1474,1950))
    detail(187,'105r',(586,1076,966,1276))
    detail(175,'label81',(667,1039,1047,1239))
    detail(88,'44v2',(1613,810,1993,1010))
    detail(181,'label222',(791,910,1171,1110))
    detail(169,'94r',(738,758,1118,958))
    detail(178,'101r-triple',(4890,1983,5390,2193))
    detail(93,'47r-triple',(220,721,720,931))
    detail(173,'96r-long',(729,315,1509,560))
    detail(177,'100r-long',(618,1414,1398,1659))
    detail(178,'140-context',(533,1320,1378,2406))
    detail(88,'44v-context',(1500,410,2625,1063))
    detail(7,'earlier3r',(507,2010,887,2210))
    detail(175,'label68',(321,91,701,291))
    detail(175,'label76',(2008,134,2388,334))
    detail(8,'3v',(1546,1151,1926,1351))
