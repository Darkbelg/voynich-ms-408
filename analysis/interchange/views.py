"""Preserve original pixels at all discussed locations, including neighbouring writing."""
from pathlib import Path
import csv, subprocess, hashlib
P=Path(__file__).resolve().parent
S=P/'../grounding'
sources={int(d['order']):d for d in csv.DictReader(open(S/'sources.tsv'),delimiter='\t')}
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
chosen=[
(85012012,85012028,687,1133,1195,1231),(135082002,135082018,454,2936,1091,3035),
(136052019,136052035,1325,2488,1962,2595),(153003010,153003026,562,957,1109,1058),
(153010021,153010037,918,1342,1427,1436),
(142007015,142007031,1552,665,2158,793),
(139016029,139016045,1552,871,2148,965),(139017017,139017029,1016,901,1584,1000),
(139023005,139023021,691,1258,1295,1360),(139030015,139030031,1654,1704,2243,1804),
(139018025,139018036,1579,992,2008,1066),(139020030,139020038,1683,1105,2066,1194),
(139038019,139038027,1350,2189,1779,2284),(140020023,140020034,1970,1934,2379,2049),
(149015008,149015019,544,1521,951,1618),(149024026,149024034,1440,2100,1838,2199),
(151014029,151014037,1440,1135,1832,1228),(195012029,195012040,1266,767,1589,857),
(145032006,145032016,737,2368,1270,2479),(191025008,191025018,757,1611,1243,1706),
(140022024,140022033,1911,2066,2451,2169),(141039002,141039011,428,2543,1013,2652),
(139018022,139018036,1471,991,2008,1069),(139020027,139020038,1568,1105,2066,1194),
(139037013,139037024,1136,2129,1599,2220),(139048012,139048026,1252,2785,1851,2879),
(194042020,194042033,1265,2579,1685,2667)]
(P/'details').mkdir(exist_ok=True)
data=[]
for i,(first,last,x,y,r,b) in enumerate(chosen):
    n=first//1000000
    d=sources[n]
    orig=S/d['file']
    assert digest(orig)==d['sha256']
    for kind,dx,dy in [('detail',40,20),('context',290,180)]:
        f=P/'details'/f'{first}-{kind}.png'
        l=max(0,x-dx);t=max(0,y-dy)
        w=min(r+dx,int(d['width']))-l;h=min(b+dy,int(d['height']))-t
        subprocess.run(['vips','crop',orig,f,*map(str,(l,t,w,h))],check=True)
        data.append(dict(folio='f'+d['yale_label'],first=first,last=last,box=f'{x} {y} {r} {b}',image=str(f.relative_to(P)),x=l,y=t,width=w,height=h,sha256=digest(f),
            source=d['file'],yale=d['yale_original_url'],institution=d['institution'],retrieved=d['retrieved'],original_sha256=d['sha256']))
with (P/'views.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=data[0],delimiter='\t',lineterminator='\n')
    out.writeheader();out.writerows(data)
