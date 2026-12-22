from read import *
for n,low,left,right in [(206,0,0,0),(205,2920,110,2210),(204,2860,190,2510),(203,2850,90,2320),(202,2850,245,2510),(201,2740,100,2270)]:
 a=Image.open(root+d[n]);w,h=a.size
 if n==206:
  a.crop((280,920,760,2700)).save('206l.png');a.crop((750,2650,1860,3330)).save('206s.png');continue
 for name,y,ht in [('m',1400,320),('z',low,440)]:a.crop((0,y,w,y+ht)).save(f'{n}{name}.png')
 i=Image.new('RGB',(480,h));i.paste(a.crop((left,0,left+240,h)));i.paste(a.crop((right,0,right+240,h)),(240,0));i.thumbnail((220,1800));i.save(f'{n}r.png')
