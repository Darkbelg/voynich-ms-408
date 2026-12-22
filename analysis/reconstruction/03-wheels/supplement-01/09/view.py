from PIL import Image
import glob,sys
Image.MAX_IMAGE_PIXELS=None
n,*a=map(int,sys.argv[1:])
i=Image.open(glob.glob('../../../../../images/%s_*'%n)[0])
print(i.size)
if not a:i.thumbnail((820,500));i.save(str(n)+'.jpg')
while a:
 x,y,w,h,*a=a
 i.crop((x,y,x+w,y+h)).save(f'{n}-{x}-{y}.png')
