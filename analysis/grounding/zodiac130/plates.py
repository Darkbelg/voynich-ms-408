"""Recreate inspection pictures from the ordinary TIFFs and the rotated windows."""
from packet import here, shot, src, vips
from pathlib import Path
import tempfile
with tempfile.TemporaryDirectory(dir=here) as parent:
    a,b=Path(parent)/'a.v',Path(parent)/'b.v'
    def page(n):return next((here.parents[2]/'images').glob(f'{n:03d}_*.tif'))
    vips('thumbnail',src,here/'spread.jpg',2200)
    for name,l,t,w,h,thumb in [('bulls',430,405,3800,2040,1900),('gemini',4160,160,1940,2290,1350),('cancer',5860,249,2370,2460,1470)]:
        vips('crop',src,a,l,t,w,h)
        vips('thumbnail',a,here/(name+'.jpg'),thumb)
    vips('crop',page(4),here/'plant.png',575,2280,940,505)
    vips('crop',src,a,6150,982,560,716)
    vips('rot',a,here/'line.png','d90')
    vips('crop',page(132),a,729,1460,679,852)
    vips('rot',a,here/'later.png','d90')
    vips('crop',here/'later.png',here/'bar3.png',305,180,338,166)
    shot(here/'bar1.png',4704,1120,59,338,166)
    shot(here/'bar2.png',6482,1480,90,338,166)
    vips('crop',src,a,4030,1350,1180,1180)
    vips('rotate',a,b,133)
    vips('smartcrop',b,here/'dress.png',930,727,'--interesting','centre')
    for folder,name,columns in [('packet','cards.jpg',3),('controls','controls.png',4)]:
        vips('arrayjoin',' '.join(str(f) for f in sorted((here/folder).glob('*.png'))),here/name,'--across',columns,'--shim',6)
    vips('arrayjoin',' '.join(str(here/'packet'/k) for k in ('03.png','10.png')),a,'--across',1,'--shim',1)
    vips('resize',a,here/'close.png',4)
    vips('arrayjoin',' '.join(str(here/k) for k in ('bar1.png','bar2.png','bar3.png')),here/'bars.png','--across',1,'--shim',5)
