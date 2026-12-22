import sys
from PIL import Image
A='./analysis/'
name,path,box,z=sys.argv[1:5]
im=Image.open(A+path).convert('RGB')
b=tuple(map(int,box.split(',')))
c=im.crop(b); z=float(z); c=c.resize((int(c.width*z),int(c.height*z)),Image.LANCZOS)
c.save(A+'claim-review/packets/work/vp2-'+name+'.jpg',quality=90); print(name,c.size)
