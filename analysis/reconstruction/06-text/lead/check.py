from sources import *
cases={183:[1045,1450],185:[920,1920],191:[1221,1922,3033],192:[2810],194:[1095],195:[1115],196:[1370,2705],199:[352,2802],201:[989,1484,1638,1903],202:[1677,1893,2112],203:[2413],205:[2003]}
a=Image.new('RGB',(1800,((sum(map(len,cases.values()))+2)//3)*200),'white')
i=0
for s,ys in cases.items():
 b=Image.open(original(s))
 for y in ys:
    x=i%3*600;v=i//3*200
    a.paste(b.crop((950,y-90,1450,y+90)),(x+90,v+10));d=ImageDraw.Draw(a)
    d.text((x+1,v+87),f'{s}/{y}',fill='black',font_size=16)
    d.line((x+80,v+100,x+102,v+100),fill='red');i+=1
a.save('lead/check.jpg',quality=95)
