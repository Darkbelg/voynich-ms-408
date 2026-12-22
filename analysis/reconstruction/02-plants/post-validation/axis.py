from prepare import *
from PIL import ImageDraw,ImageFont
Path('axis').mkdir(exist_ok=True)
for t in read('regions.csv'):
 if t['region'] not in ['top','lower','upper','band']:continue
 x,y,X,Y=[int(t[k]) for k in ('x0','y0','x1','y1')]
 im=Image.open(t['file'])
 out=Image.new('RGB',(X-x+100,Y-y+40),'white');out.paste(im,(50,20))
 d=ImageDraw.Draw(out)
 for j in range((y+49)//50*50,Y,50):
  v=j-y+20
  for a in [0,X-x+50]:
   d.text((a+2,v-8),str(j),fill='black',font_size=14)
  d.line((41,v,49,v),fill='black')
  for i in range((x+99)//100*100,X,100):
   u=i-x+50
   d.ellipse((u-1,v-1,u+1,v+1),fill='#ff0088')
 for i in range((x+99)//100*100,X,100):
  for a in [1,Y-y+20]:d.text((i-x+34,a),str(i),fill='black',font_size=14)
 out.save('axis/'+Path(t['file']).name)
