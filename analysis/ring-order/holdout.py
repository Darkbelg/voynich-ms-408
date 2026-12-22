from pathlib import Path
import csv
from PIL import Image
pages='19v 40r 79r 99r 106v 113r'.split()
sources={a['yale_label']:a for a in csv.DictReader(open('../../index.csv'))}
out=Image.new('RGB',(1800,465),'white')
for i,page in enumerate(pages):
 im=Image.open('../../'+sources[page]['file'])
 im.thumbnail((300,455))
 out.paste(im,(i*300,0))
out.save('fresh/selection.jpg',quality=90)
out=Image.new('RGB',(1470,3*400),'white')
with open('fresh/origins.txt','w') as f:
 for i,(l,t) in enumerate([(89,24),(24,68),(42,12),(39,75),(46,6),(15,6)]):
  pg=pages[i];im=Image.open('../../'+sources[pg]['file'])
  x,y=[round(c*im.width/300) for c in (l,t)]
  view=im.crop((x,y,x+1470,y+800))
  view.save('fresh/'+pg+'.png')
  out.paste(view.resize((735,400)),(i%2*735,i//2*400))
  print(pg,x,y,file=f)
out.save('fresh/windows.png')
