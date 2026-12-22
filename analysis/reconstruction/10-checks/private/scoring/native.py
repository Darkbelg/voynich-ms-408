from PIL import Image,ImageDraw,ImageFont
import csv
from pathlib import Path
src=Path('shape/judge')
rows=list(csv.DictReader(open(src/'addresses.csv')))
font=ImageFont.load_default(size=12)
for i in range(0,len(rows),8):
    sheet=Image.new('RGB',(1040,1344),'#eeeeee')
    d=ImageDraw.Draw(sheet)
    for j,r in enumerate(rows[i:i+8]):
        x=520*(j%2)+40;y=336*(j//2)+28
        im=Image.open(src/(r['id']+'.png')).crop((40,28,920,588)).resize((440,280),Image.Resampling.NEAREST)
        sheet.paste(im,(x,y))
        d.text((x-38,y-26),r['id'],font=font,fill='black')
        for k in range(-200,201,10):
            a=x+220+k
            for b,s in ((y,-1),(y+279,1)):
                d.line((a,b+s,a,b+s*(8 if k%40==0 else 4)),fill='black' if k else 'red')
                if k%40==0:d.text((a,b+s*16),str(k),anchor='mm',font=font,fill='black' if k else 'red')
        for k in range(-120,121,10):
            b=y+140+k
            for a,s in ((x,-1),(x+439,1)):
                d.line((a+s,b,a+s*(8 if k%40==0 else 4),b),fill='black' if k else 'red')
                if k%40==0:d.text((a+s*23,b),str(k),anchor='mm',font=font,fill='black' if k else 'red')
    sheet.save(src/f'page{i//8+1:02}.png')
