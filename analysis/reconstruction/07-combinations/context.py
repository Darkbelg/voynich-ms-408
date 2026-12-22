from prepare import *
from PIL import ImageDraw
for line in open('shortlist.txt'):
    s,*ids=map(int,line.split())
    im=Image.open(root/index[s]['file'])
    sheet=Image.new('RGB',(4*340,((len(ids)+3)//4)*160),'white')
    d=ImageDraw.Draw(sheet)
    for k,j in enumerate(ids):
        r=next(r for r in read('fresh.csv') if int(r['scan'])==s and int(r['id'])==j)
        x,y=int(r['x']),int(r['y'])
        u,v=k%4*340,k//4*160
        sheet.paste(im.crop((x-155,y-75,x+165,y+75)),(u,v))
        d.text((u+2,v+2),f'{j} {x},{y}',fill='black')
        d.line((u+155,v+150,u+155,v+157),fill='red',width=2)
    sheet.save(f'cards/c{s}.png')
