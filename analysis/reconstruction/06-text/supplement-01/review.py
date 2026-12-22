from register import *
def sheet(name,boxes,wide,height,scale=1):
 a=Image.new('RGB',(wide,height*len(boxes)),'white')
 for i,(s,x,y,X,Y) in enumerate(boxes):
    u=safe[s][0];b=desk(s).crop((x-u,y-100,X-u,Y-100))
    b.thumbnail((wide,height-24));a.paste(b,(0,height*i+24))
    ImageDraw.Draw(a).text((5,height*i),f'{s}   {x} {y} {X} {Y}',fill='black',font_size=16)
 a.save(name+'.jpg',quality=96)
if __name__=='__main__':
 sheet('foot',[(s,safe[s][0],2750,safe[s][1],3380) for s in safe if s in [191,192,194,196,198,203]],920,300)
 sheet('critical',[(194,590,1950,1660,2280),(196,530,1410,1540,1810),(192,485,1850,1485,2220),(193,295,1150,1440,1560)],1150,430)
