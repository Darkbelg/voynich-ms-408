"""Reproduce the evidence windows with libvips. No tracing or recolouring."""
import subprocess, csv, tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
scan=here/'../../images/158_85v_and_86r_foldout_1006231.tif'
def vips(*params):
    subprocess.run(['vips',*map(str,params)],check=True)
# x, y, width and height in original pixels. Degrees clockwise for display.
details = [
 ('walls',5740,805,650,1040,90),
 ('small',6500,1680,410,370,180),
 ('tower',5820,920,525,760,90),
 ('long',2620,5660,965,615,0),
 ('leg',3050,5730,470,410,0),
 ('rim',6030,1340,898,1030,180),
 ('two',6025,1490,805,560,180),
 ('three',6320,2010,620,875,180),
 ('link',6000,1410,1180,1470,180),
 ('beyond',5250,980,620,710,90),
 ('pass',4800,550,1620,1400,90),
 ('circle',5260,125,2530,2560,90),
 ('edge',5850,295,1190,925,90),
 ('capped',2570,880,1140,1010,270),
 ('collar',2660,985,784,700,270),
 ('shafts',5750,5040,1310,1280,270),
 ('six',3470,2670,1680,1360,0),
 ('spikes',3560,2160,1320,770,0),
 ('arcs',4870,5480,970,990,0),
 ('chevrons',3790,4730,1030,940,0),
 ('dashes',5600,2860,1710,1590,180),
 ('wave',2410,5090,1510,1300,0),
 ('rim-end',6790,1270,610,645,180),
 ('gates',6340,1550,730,650,180),
]
maps=[
 ('riva',1240,2510,275,370,0),
 ('malcesine',1410,3300,300,290,270),
 ('torri',1170,3450,665,1380,270),
 ('peschiera',1450,5660,530,557,0),
 ('serraglio',1630,5850,1940,620,0),
 ('mantova',3360,7200,1170,1050,0),
 ('verona',2830,3770,1390,1410,0),
 ('garda',770,4630,1240,1520,0),
 ('town',950,5365,195,280,90),
 ('eastshore',1450,4580,495,885,270),
 ('lazise',1570,5130,240,240,270),
]
with tempfile.TemporaryDirectory(dir=here) as work, (here/'windows.csv').open('w') as fp:
    writer=csv.writer(fp)
    writer.writerow(['image','source','x','y','width','height','degrees_clockwise'])
    a=Path(work)/'a.tif'
    for k,path in [(details,scan),(maps,here/'originals/almagia.jpg')]:
        for name,x,y,w,h,ang in k:
            ext='png' if name in ('walls','tower','small','three','beyond','long','leg','lazise','town','malcesine','riva') else 'jpg'
            out=here/'views'/(name+'.'+ext)
            writer.writerow([out.relative_to(here),path.relative_to(here),x,y,w,h,ang])
            vips('crop',path,a,x,y,w,h)
            vips('rot',a,str(out)+('[Q=97]' if ext=='jpg' else ''),'d'+str(ang))
    vips('thumbnail',scan,a,2400)
    vips('rot',a,str(here/'views/foldout.jpg')+'[Q=93]','d270')
    vips('thumbnail',here/'originals/durer.jpg',str(here/'views/trento.jpg')+'[Q=94]',1480)
