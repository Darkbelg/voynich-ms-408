from register import *
for i,(s,ys) in enumerate(anchors()):
 x,X=safe[s]
 if i%2==0:a=Image.new('RGB',(1740,1190),'white')
 u=i%2*870
 b=desk(s).resize(((X-x)//3,1100))
 a.paste(b,(u+50,40))
 d=ImageDraw.Draw(a);d.text((u+150,4),str(s),fill='black',font_size=21)
 for n,y in enumerate(ys,1):
    v=(y-100)//3+40
    d.text((u+9,v),str(n),fill='black',font_size=12,anchor='lm')
    d.line((u+30,v,u+54,v),fill='blue')
 if i%2 or s==205:a.save(f'overview-{i//2}.jpg',quality=95)
