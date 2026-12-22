from inputs import *
Path('guides').mkdir(exist_ok=True)
areas=[(7,300,460,1460,1400),(7,300,1520,2320,2660),(8,520,340,2020,1680),(21,300,320,2080,1540),(22,800,380,2640,1120),(33,240,380,2320,1640),(34,700,600,2120,2560),(59,320,420,2160,1140),(59,320,1820,2180,2620),(60,660,380,2660,1560)]
rows=[]
for j,(s,x,y,t,v) in enumerate(areas,1):
 assert s in S
 i=Image.open(root/idx[s]['file']).crop((x,y,t,v))
 w,h=i.width//2,i.height//2
 o=Image.new('RGB',(w+80,h+40),'white');o.paste(i.resize((w,h),Image.Resampling.LANCZOS),(40,20));d=ImageDraw.Draw(o)
 for k in range((x+99)//100*100,t,100):
  for Y in [2,h+23]:d.text(((k-x)//2+28,Y),str(k),fill='black')
 for k in range((y+49)//50*50,v,50):
  for X in [3,w+44]:d.text((X,(k-y)//2+13),str(k),fill='black')
 p=f'guides/{j:02}.png';o.save(p)
 rows.append([s,idx[s]['yale_label'],x,y,t,v,p])
write('guides.csv','scan panel x0 y0 x1 y1 crop',rows)
