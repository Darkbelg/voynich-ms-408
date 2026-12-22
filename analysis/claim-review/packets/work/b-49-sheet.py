import sys
from PIL import Image,ImageDraw
o=sys.argv[1];n=sys.argv[2:];h=900
a=[Image.open(f'b-49-x-{i}.jpg').convert('RGB') if not i.startswith('b-') else Image.open(i).convert('RGB') for i in n]
a=[i.resize((int(i.width*h/i.height),h)) for i in a]
c=Image.new('RGB',(sum(i.width for i in a),h+24),'white');x=0;d=ImageDraw.Draw(c)
for i,m in zip(a,n):c.paste(i,(x,24));d.text((x+5,5),m,fill=0);x+=i.width
c.save(o);print(c.size)
