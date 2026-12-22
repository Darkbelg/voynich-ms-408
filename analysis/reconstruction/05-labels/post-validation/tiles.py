from prepare import *
guide=[]
for s in sorted(scans):
 with Image.open(root/src[s]['file']) as im:
  w,h=im.size
  def tile(kind,box):
   p='context/%d_%d_%d_%d_%d.png'%((s,)+box)
   im.crop(box).save(p,compress_level=2)
   guide.append([s,nav[s]['panel'],kind,*box,p])
  for ya,yb in [(0,1030),(875,1920),(1770,2810),(2660,h)]:
   for xa,xb in [(0,w//2+100),(w//2-100,w)]:tile('surface',(xa,ya,xb,yb))
  for ya,yb in [(195,700),(530,1020),(850,1450)]:
   tile('band',(210 if s==173 else 440,ya,1720 if s==173 else (2560 if ya==195 else 1640),yb))
  tile('edge',(0,310,180,1290) if s==173 else (165,355,360,1955))
  if s==174:tile('edge',(165,1810,360,3300))
write('guide.tsv','scan panel kind x0 y0 x1 y1 file',guide)
