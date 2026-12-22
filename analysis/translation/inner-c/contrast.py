from view import *
if __name__=='__main__':
    image=Image.open(P)
    pieces=[('A',72,52),('B',94,54),('C',115,43),('D',145,57)]
    frame=Image.new('RGB',(1800,1020),'white')
    d=ImageDraw.Draw(frame)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for i,(name,x,y) in enumerate(pieces):
        xx=900*(i%2); yy=510*(i//2)
        p=crop(image,name,5,(x,y,x+170,y+93))
        frame.paste(p,(xx+12,yy+36))
        d.text((xx+15,yy+4),f'{name}    x {x}–{x+170}      y {y}–{y+93}',font=font,fill='black')
    frame.save(D/'contrast.png')
