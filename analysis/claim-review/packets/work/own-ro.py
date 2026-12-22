import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
P=Path('.'); SC={int(r['order']):r['file'] for r in csv.DictReader(open(P/'index.csv'))}
def cut(s,b):
    f=P/SC[s] if isinstance(s,int) and (P/SC[s]).exists() else P/'images'/SC[s] if isinstance(s,int) else P/s
    im=Image.open(f).convert('RGB'); return im.crop(b) if b else im
F=ImageFont.load_default(26)
def sheet(n,parts,cols,w,h):
    rows=-(-len(parts)//cols); S=Image.new('RGB',(cols*w,rows*(h+36)),'white'); d=ImageDraw.Draw(S)
    for k,(t,s,b) in enumerate(parts):
        im=cut(s,b); q=min((w-10)/im.width,h/im.height); im=im.resize((max(1,int(im.width*q)),max(1,int(im.height*q))),Image.LANCZOS)
        x,y=(k%cols)*w,(k//cols)*(h+36); d.text((x+4,y+3),t,fill='black',font=F); S.paste(im,(x,y+36))
    S.save(f'./analysis/claim-review/packets/work/{n}.jpg',quality=88); print(S.size)
sheet('own-ro-1',[('V130 f101r gap',178,(2700,1200,3500,2300)),('V131 f102v2',181,(200,150,2698,3700)),('L019 V44 band',182,(380,900,720,1250)),('L062 strip 156',156,(420,600,710,3300)),('L062 f76v 138',138,(330,500,900,3200)),('L063 sliver 127',127,(0,500,330,3000)),('L063 f69v 126',126,(1650,500,2350,3000)),('L063 f70r2 126',126,(5340,0,8886,3876))],4,620,760)
sheet('own-ro-2',[('D021 f71v',130,(374,321,2557,2541)),('D021 f72r1',130,(2134,297,4346,2431)),('D021 Gemini',130,(4030,1450,4750,2300)),('D032 calc f72r3',130,(5750,1450,6500,2250)),('D032 calc f73v',134,(557,690,1507,1500)),('D032 no star f73v',134,(542,1675,1712,2715))],3,900,860)
sheet('own-ro-3',[('V44 band x4, scan 182',182,(410,970,670,1160)),('V44 blue less strong',182,(410,970,670,1160)),('V45 dense red',182,(430,1980,740,2190)),('V42 f102v2 for comparison',181,(290,520,620,760))],2,1250,900)
from PIL import ImageOps
r=cut(182,(410,970,670,1160)).split()[0]; ImageOps.autocontrast(r,cutoff=1).resize((1300,950),Image.LANCZOS).save('./analysis/claim-review/packets/work/own-ro-4.jpg',quality=92)
sheet('own-ro-5',[('156',156,(300,500,760,3300)),('154',154,(300,500,760,3300)),('150',150,(300,500,760,3300)),('146',146,(300,500,760,3300)),('142',142,(330,500,790,3300)),('138',138,(330,500,900,3300))],6,420,1700)
M='analysis/manuscript-shelf/pages/cpp_10a_135/'; F2='analysis/recipe-parallels/women/originals/florence/'
sheet('own-ro-6',[('Clm 5905 f130r',"analysis/reproductive-tests/01-plants/originals/130.jpg",(300,60,1050,900)),('Vienna 2644 f31v','analysis/medieval-reference/cases/latin/originals/c066.jpg',(260,201,1375,1405)),('f1v',4,(1100,300,1900,900)),('view 12',M+'p-011.jpg',(441,1200,994,1366)),('view 13',M+'p-012.jpg',(150,1140,700,1310)),('view 19 full',M+'p-018.jpg',(135,260,670,400)),('111r',F2+'226.jpg',None),('111v',F2+'227.jpg',None),('112r',F2+'228.jpg',None)],3,860,760)
