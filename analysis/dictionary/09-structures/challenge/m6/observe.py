from PIL import Image,ImageDraw,ImageFont
import csv
im=Image.open('../../../../../images/131_72v_part_1006204.tif').convert('RGB').crop((3530,0,5976,3794))
ov=im.copy()
d=ImageDraw.Draw(ov)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',15)
boxes={}
for r in csv.DictReader(open('../../../08-concordance/mapping/groups.csv')):
 if r['scan']!='131' or int(r['x1'])<=3530: continue
 x,y,X,Y=[int(r[k]) for k in ('x0','y0','x1','y1')]
 id=r['box']
 boxes[id]=(x,y,X,Y)
 d.rectangle((x-3530,y,X-3531,Y-1),outline='#036df6',width=2)
 d.text((max(0,x-3530),y-17),id,fill='#062bd8',stroke_width=1,stroke_fill='white',font=font)
if __name__=='__main__':
 ov.resize((1223,1897)).save('full.jpg',quality=90)
