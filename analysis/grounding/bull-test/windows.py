from census import *
from tempfile import TemporaryDirectory
def v(*args):subprocess.run(['vips', *map(str,args)],check=True)
def source(n):return next((HERE.parents[2]/'images').glob('%03d_*.tif'%n))
def window(out,n,x,y,degrees,w,h):
    if not degrees:
        v('crop',source(n),out,x-w//2,y-h//2,w,h)
        return
    with TemporaryDirectory(dir=HERE) as tmp:
        a,b=Path(tmp)/'raw.v',Path(tmp)/'turned.v'
        d=max(w,h)+80
        v('crop',source(n),a,x-d//2,y-d//2,d,d)
        v('rotate',a,b,(-degrees)%360)
        v('smartcrop',b,out,w,h,'--interesting','centre')
if __name__=='__main__':
    dest=HERE/'plates'
    dest.mkdir(exist_ok=True)
    windows=[(80,1265,1587,0),(130,1231,1546,232),(19,974,642,0),(125,1284,650,0),(130,4960,1586,225),(48,1776,612,0),(89,590,1250,0),(130,2994,1386,269),(161,1000,2140,0),(196,1252,2557,0)]
    for i,coords in enumerate(windows,1):
        window(dest/f'{i:02}.png',*coords,552,232)
    save('plates.tsv',[dict(plate=i,scan=n,x=x,y=y,angle=d) for i,(n,x,y,d) in enumerate(windows,1)])
    v('arrayjoin',' '.join(str(f) for f in sorted(dest.glob('*.png'))),HERE/'sheet.png','--across',2,'--shim',6)
    window(HERE/'row.png',48,1980,615,0,940,247)
