from overview import src
from PIL import Image,ImageDraw
for i,(s,(x,y,w,h)) in enumerate(zip(src,[(750,1750,1200,470),(770,1720,1200,460),(800,450,1200,390),(0,128,780,295),(1850,380,1000,380),(0,60,1100,230),(0,20,311,130),(100,460,980,590),(0,125,800,250)])):
 a=Image.open(s).crop((x,y,x+w,y+h)).convert('RGB');g=Image.new('RGB',(w+65,h+20),'white');g.paste(a,(40,20));d=ImageDraw.Draw(g)
 for j in range(0,w,50):d.text((40+j,2),str(x+j),fill='black')
 for j in range(0,h,20):d.text((3,15+j),str(y+j),fill='black');d.text((42+w,15+j),str(y+j),fill='black')
 g.save('derived/loc'+str(i)+'.png')
