from PIL import Image,ImageDraw
import csv
for r in csv.DictReader(open('../pilot.csv')):
 i=r['id']; x,y,u,v=[int(r[k]) for k in ('x0','y0','x1','y1')]
 a=Image.open('../'+r['context']); ox=int(r['crop_x0']); oy=int(r['crop_y0'])
 l=x-60;t=y-60;w=u-x+120;h=v-y+120
 view=a.crop((l-ox,t-oy,u+60-ox,v+60-oy)).convert('RGB')
 d=ImageDraw.Draw(view)
 for j in range(0,u+60,100):
  for k in [0,h-19]: d.text((j-l,k),str(j),fill='blue')
 for j in range(0,v+60,100):
  for k in [0,w-32]: d.text((k,j-t),str(j),fill='blue')
 d.rectangle((59,59,w-60,h-60),outline='#2288aa')
 view.save('views/'+i+'.jpg',quality=95)
