"""Colour excerpts, via libvips. Extent is in original pixels before rotation."""
from pathlib import Path
import subprocess as sp,tempfile
base=Path(__file__).resolve().parent
def v(*args):sp.run(['vips',*map(str,args)],check=True)
def crop(name,n,x,y,ccw,w,h):
    src=next((base/'../../../images').glob('%03d_*.tif'%n))
    dst=base/f'{name}.jpg[Q=95]'
    if not ccw:
        v('crop',src,dst,x-w//2,y-h//2,w,h)
        return
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        a,b=Path(tmp)/'raw.v',Path(tmp)/'turned.v'
        d=min(2*x,2*y,int((w*w+h*h)**0.5)+12)
        v('crop',src,a,x-d//2,y-d//2,d,d)
        v('rotate',a,b,(-ccw)%360)
        v('smartcrop',b,dst,w,h,'--interesting','centre')
if __name__=='__main__':
    for fields in [
        ('rare',124,919,2072,-104,526,266),('bath',139,347,2816,0,476,238),('jars',176,1974,2306,0,534,267),('late',196,1363,3121,0,520,260),('plant2',171,2179,737,0,506,254),
        ('spots',124,7368,2489,144,426,212),('fish',127,1717,802,-16,426,212),('two',170,3723,657,0,426,212),('cross',101,827,1081,0,426,212),
        ('hollow',123,1048,2310,0,532,268),('leaf1',44,835,1181,0,526,266),('leaf2',46,2088,868,0,526,266),('taurus',130,2899,902,325,478,240),
        ('star',123,2070,1110,0,500,310),('plant',106,1662,1013,0,572,302),('rim',125,279,1978,-112,426,228),
        ('bull',130,1847,1576,108,474,294),('twins',130,5726,759,45,474,294),('herb',169,1929,461,0,548,274),
        ('common',3,637,1276,0,370,180),('gap',138,1271,528,0,370,180),
    ]:crop(*fields)
