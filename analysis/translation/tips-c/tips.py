from views import *
b=Image.new('RGB',(1480,1230),'white')
d=ImageDraw.Draw(b)
for i,(scan,x,y) in enumerate([(6,1320,654),(43,1248,511),(43,1114,1975),(49,651,742),(178,4025,2284),(178,4253,2261)]):
    a=Image.open(ROOT/sources[scan]['file']).crop((x,y,x+88,y+46))
    xx,yy=10+i%2*740,25+i//2*410
    b.paste(a.resize((704,368),Image.Resampling.NEAREST),(xx,yy))
    d.text((xx,yy-20),f'{scan} x{x}-{x+88} y{y}-{y+46}',fill='black')
b.save(H/'tips.png')
