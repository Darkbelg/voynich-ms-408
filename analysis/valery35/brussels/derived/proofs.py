from PIL import Image,ImageDraw
from pathlib import Path
for name,nums,box,w,cols in [('starts',list(range(13,44,2)),(340,340,2350,800),760,2),('ends',[3,4,5,6,38,39,40,41,71,72,73,74,75,76,77,78,79,80,81,82],(0,0,2750,3600),305,4),('starts2',list(range(45,76,2)),(340,340,2350,800),760,2)]:
 h=int((box[3]-box[1])*w/(box[2]-box[0]))+15
 out=Image.new('RGB',(w*cols,h*((len(nums)+cols-1)//cols)),'white')
 for idx,i in enumerate(nums):
  p=Path(f'originals/5097-99/p{i:02}.jpg')
  if not p.exists():continue
  im=Image.open(p).crop(box)
  im.thumbnail((w,h-15));out.paste(im,(idx%cols*w,idx//cols*h))
  ImageDraw.Draw(out).text((idx%cols*w+10,idx//cols*h+h-14), str(i),fill='black')
 out.save(f'derived/{name}.png')
