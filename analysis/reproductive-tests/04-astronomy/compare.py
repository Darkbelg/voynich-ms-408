from PIL import Image,ImageDraw
from pathlib import Path
import math,csv
def scan(n):
    return Image.open(next(Path('../../../images').glob(str(n)+'_*.tif')))
def extract(im,x,y,w,h,ang):
    a,b=math.cos(ang),math.sin(ang)
    return im.transform((w,h),Image.Transform.AFFINE,(a,-b,x-a*w/2+b*h/2,b,a,y-b*w/2-a*h/2),Image.Resampling.BICUBIC)
def save(im,name,width):
    im.thumbnail((width,3000))
    im.save('views/'+name+'.jpg',quality=94)
im=scan(126)
out=Image.new('RGB',(4*405,7*123),'white')
for j,r in enumerate(r for r in csv.DictReader(open('../../sky/scan-126/crops/coordinates.csv')) if r['region']=='spoke'):
    x,y=[(int(r[k+'0'])+int(r[k+'1_exclusive']))/2 for k in 'xy']
    t=math.atan2(1742-float(r['tip_y_approx']),1881-float(r['tip_x_approx']))
    u,v=j%4*405,j//4*123
    out.paste(extract(im,x,y,370,119,t),(u+30,v))
    ImageDraw.Draw(out).text((u+6,v+45),str(j+1),fill='black')
save(out,'spokes',1620)
im=scan(123)
save(im.crop((4750,1130,6000,1800)),'group',1250)
out=Image.new('RGB',(4*385,3*145),'white')
for j,r in enumerate(csv.DictReader(open('../../sky/sparse.csv'))):
    x,y,z,w=[int(r[k]) for k in ['x1','y1','x2','y2']]
    u,v=j%4*385,j//4*145
    out.paste(extract(im,(x+z)/2,(y+w)/2,360,140,math.atan2(w-y,z-x)),(u+23,v))
    ImageDraw.Draw(out).text((u,v+50),r['id'],fill='black')
save(out,'gaps',1540)
for n,box in [(123,(4590,420,7330,3160)),(126,(720,570,3030,2890)),(158,None),(121,(2590,390,4740,2540)),(130,(6400,800,7620,2120)),(124,(3510,700,5600,2730))]:
    im=scan(n)
    if box: im=im.crop(box)
    im.thumbnail((740,740))
    out=Image.new('RGB',(1480,1480),'white')
    for j in range(4): out.paste(im.rotate(90*j,expand=True),(740*(j%2),740*(j//2)))
    save(out,str(n),1480)
# Sector locations after Bouchard, 2026-11-18-sept-astres/sources/SOURCES.md.
left,right=scan(121),scan(130)
out=Image.new('RGB',(960,7*145),'white')
for j,(loc,x,y,u,v) in enumerate([(31,4287,1376,6880,1157),(47,3179,1868,7130,1141),(15,3072,1312,7356,1375),(37,4036,2026,7254,1758),(34,4294,1718,6890,1810),(22,3545,854,6699,1577),(28,4174,1117,6681,1360)]):
    for i,(im,X,Y,ang,id_) in enumerate([(left,x,y,math.atan2(x-3660,1500-y),loc),(right,u,v,math.atan2(u-7010,1480-v),27+j)]):
        out.paste(extract(im,X,Y,438,140,ang),(480*i+40,145*j))
        ImageDraw.Draw(out).text((480*i+10,145*j+70),str(id_),fill='black')
save(out,'planet',960)
