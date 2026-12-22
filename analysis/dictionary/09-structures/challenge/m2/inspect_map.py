from PIL import Image,ImageDraw,ImageFont
import csv
for scan in ('129','132'):
    file=next(r['file'] for r in csv.DictReader(open('../../../../../index.csv')) if r['order']==scan)
    raw=Image.open('../../../../../'+file)
    img=raw.copy()
    d=ImageDraw.Draw(img)
    for r in csv.DictReader(open('../../../08-concordance/mapping/groups.csv')):
        if r['scan']!=scan:continue
        x,y,u,v=(int(r[k]) for k in ('x0','y0','x1','y1'))
        d.rectangle((x,y,u-1,v-1),outline='#117bff',width=2)
        d.text((x,y-16),r['box'],fill='#001199',font=ImageFont.load_default(size=14),stroke_width=1,stroke_fill='white')
    img.resize((img.width//2,img.height//2)).save(scan+'.jpg',quality=93)
