from PIL import Image,ImageDraw,ImageFont
import csv,hashlib
from pathlib import Path
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
R={int(r['order']):r for r in csv.DictReader(open(ROOT/'index.csv'))}
targets={'A':(7,867,1789,1085,1907),'B':(7,1427,2433,1562,2512),'C':(43,1107,1837,1225,1937),'D':(172,1262,1245,1445,1327)}
def ruler(img,box,scale):
    a,b,c,d=box
    w=(c-a)*scale
    h=(d-b)*scale
    canvas=Image.new('RGB',(w+60,h+50),'white')
    canvas.paste(img.crop(box).resize((w,h),Image.Resampling.NEAREST),(40,22))
    draw=ImageDraw.Draw(canvas)
    for x in range(a,c+1,10):
        p=(x-a)*scale+40
        draw.line((p,16,p,21),fill='#151515')
        draw.line((p,h+22,p,h+26),fill='#151515')
        if x%20==0 or scale>=4:
            for y in (1,h+27):draw.text((p-10,y),str(x),fill='black')
    for y in range(b,d+1,10):
        p=(y-b)*scale+22
        draw.line((32,p,39,p),fill='#151515')
        draw.text((2,p-6),str(y),fill='black')
    return canvas
if __name__=='__main__':
    for scan in [7,43,172]:
        path=ROOT/R[scan]['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==R[scan]['sha256']
        img=Image.open(path)
        small=img.copy()
        small.thumbnail((720,820))
        small.save(H/f'page{scan}.png')
        for t,(s,a,b,c,d) in targets.items():
            if scan!=s:continue
            img.crop((max(0,a-670),b-250,min(c+670,img.width),d+230)).save(H/f'{t}-row.png')
            ruler(img,(a//10*10-60,b//10*10-20,c//10*10+70,d//10*10+30),4).save(H/f'{t}-detail.png')
            if t=='A':ruler(img,(530,1760,1420,1940),2).save(H/'A-neighbours.png')
extra={'E':(172,1538,655,1708,758),'F':(172,698,1188,894,1287)}
if __name__=='__main__':
    img=Image.open(ROOT/R[172]['file'])
    for t,(s,a,b,c,d) in extra.items():
        img.crop((max(0,a-670),b-250,min(c+670,img.width),d+230)).save(H/f'{t}-row.png')
        ruler(img,(a//10*10-60,b//10*10-20,c//10*10+70,d//10*10+30),4).save(H/f'{t}-detail.png')
        ruler(img,(a//10*10-240,b//10*10-20,c//10*10+250,d//10*10+40),2).save(H/f'{t}-neighbours.png')
if __name__=='__main__':
    windows={
        'left':(7,(530,1760,900,1970),4),'right':(7,(1020,1740,1450,1940),4),
        'A-tail':(7,(940,1770,1130,1930),7),
        'B-neighbours':(7,(1240,2360,1760,2560),3),'B-fork':(7,(1420,2360,1600,2530),7),
        'C-neighbours':(43,(900,1800,1400,1980),3),'C-fork':(43,(1090,1810,1270,1960),7),
        'D-neighbours':(172,(1040,1170,1670,1360),2),'D-fork':(172,(1250,1190,1470,1350),6),
        'E-tip':(172,(1500,630,1780,770),6),'F-tip':(172,(610,1140,990,1320),4)}
    for fn,(s,box,z) in windows.items():ruler(Image.open(ROOT/R[s]['file']),box,z).save(H/(fn+'.png'))
