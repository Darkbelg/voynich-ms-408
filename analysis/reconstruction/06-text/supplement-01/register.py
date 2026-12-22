from lanes import *
def anchors():
 for line in open('bodies.txt'):
    s,*body=map(int,line.split())
    yield s,[2*y+40 for y in body]
if __name__=='__main__':
 for i,(s,ys) in enumerate(anchors()):
    x,X=safe[s];a=desk(s);u=start[s]-x
    if i%5==0:sheet=Image.new('RGB',(1800,1690),'white')
    d=ImageDraw.Draw(sheet);k=i%5*360
    sheet.paste(a.crop((u-70,0,u+540,3300)).resize((305,1650)),(k+50,30))
    d.text((k+105,3),f'{s} x={start[s]-70}',fill='black',font_size=21)
    for n,y in enumerate(ys,1):
        v=(y-100)//2+30
        d.text((k+8,v),str(n),fill='black',font_size=15,anchor='lm')
        d.line((k+30,v,k+54,v),fill='blue')
        for q in range(k+55,k+350,10):d.point((q,v),fill='#00bbff')
    if i%5==4 or s==205:sheet.save('alignment-%s.jpg'%(i//5),quality=94)
