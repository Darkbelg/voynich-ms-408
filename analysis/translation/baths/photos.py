"""Reproduce the unmarked contextual evidence from ordinary Yale scans."""
from pathlib import Path
from PIL import Image,ImageDraw
import csv
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:
    rows={int(r['order']):r for r in csv.DictReader(f)}
for start in (135,145,121):
    sky=start==121
    w,h,tw,th,n=(330,274,325,250,14) if sky else (395,560,390,530,10)
    page=Image.new("RGB",(5*w,(3 if sky else 2)*h),"white")
    for j in range(n):
        img=Image.open(R/rows[j+start]['file'])
        img.thumbnail((tw,th))
        x=j%5*w;y=j//5*h
        page.paste(img,(x,y+20)); ImageDraw.Draw(page).text((x+(120 if sky else 180),y+2),str(start+j),fill="black")
    page.save(D/("sky.jpg" if sky else f"overview{start}.jpg"),quality=90)
regions={
  146:(360,1910,2480,2770),148:(820,1510,2440,2430),141:(1090,930,2340,1690),
  6:(1170,1970,2450,2560),7:(320,1330,1920,2060),113:(1160,80,2650,730),
  172:(285,275,2390,1640),125:(320,260,2390,1010),93:(310,1000,1960,1640),
  4:(360,2150,1690,2900),74:(500,375,1810,1020),32:(350,720,1820,1490),
}
with (D/'photos.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow('scan folio rectangle crop local original'.split())
    for sc,rect in regions.items():
        row=rows[sc]
        img=Image.open(R/row['file'])
        img.crop(rect).save(D/f'{sc}.png')
        out.writerow([sc,row['yale_label'],' '.join(map(str,rect)),f'{sc}.png','../../../'+row['file'],row['yale_original_url']])
rects=[(113,(2050,151,2330,392)),(7,(1052,1630,1310,1810)),(172,(1050,605,1720,920)),(146,(978,2120,1500,2326)),(93,(934,1220,1470,1410))]
page=Image.new("RGB",(2010,3000),"white")
for i,(s,b) in enumerate(rects):
    x,y,*_=regions[s]
    im=Image.open(D/f'{s}.png').crop((b[0]-x,b[1]-y,b[2]-x,b[3]-y))
    im=im.resize((3*im.width,3*im.height))
    page.paste(im,[(0,0),(910,0),(0,740),(0,1700),(0,2330)][i])
page.save(D/"zoom.jpg",quality=95)
