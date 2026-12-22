from views import *
b=Image.new('RGB',(1490,2100),'white')
d=ImageDraw.Draw(b)
for i,(scan,x,y) in enumerate([(43,1292,535),(43,1144,1999),(43,1292,1943)]):
    a=Image.open(ROOT/sources[scan]['file']).crop((x,y,x+122,y+55))
    xx,yy=10,24+i*700
    b.paste(a.resize((1464,660),Image.Resampling.NEAREST),(xx,yy))
    for j in range(0,122):
        if (j+x)%5:continue
        d.text((xx+j*12,yy-20),str(x+j),fill='black')
        d.line((xx+j*12,yy-8,xx+j*12,yy),fill='black')
    d.text((xx,yy+662),f'{scan} x{x}-{x+122} y{y}-{y+55}',fill='black')
b.save(H/'ends.png')
