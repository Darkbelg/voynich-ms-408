from inputs import *
from PIL import ImageChops
views=read('views.csv');sources=read('sources.csv');guides=read('guides.csv');details=read('details.csv')
with open('sources.md','w') as f:
 print('# Source and crop register\n\nYale University Library, Beinecke MS 408. Indexed originals already local. Acquisition date and upstream revision unknown. No new retrieval. Source dimensions, image IDs, URLs and SHA-256 values are in [sources.csv](sources.csv). [Local Yale index](../../../../index.csv) · [filtered geometry](navigation.csv) · [strip extents](views.csv) · [guide extents](guides.csv) · [detail extents](details.csv).\n',file=f)
 for r in sources:
  s=int(r['scan']);assert s in S
  im=Image.open(r['local']);assert im.size==(int(r['width']),int(r['height']))
  print(f"## {s:03} · {r['panel']}\n\n[Local TIFF]({r['local']}) · [Yale {r['image_id']}]({r['yale']}) · [Overview](views/{s:03}.jpg)\n",file=f)
  last=0
  for w in views:
   if w['scan']!=r['scan']:continue
   a,b=int(w['crop_top']),int(w['crop_bottom'])
   assert int(w['y0'])==last and a<=last and int(w['x0'])==0 and int(w['x1'])==im.width
   last=int(w['y1']);assert last<=b
   o=Image.open(w['view'])
   assert o.size==(im.width+90,b-a+48)
   assert ImageChops.difference(o.crop((44,24,44+im.width,24+b-a)),im.crop((0,a,im.width,b)).convert('RGB')).getbbox() is None
   print(f"[{w['id']}]({w['view']})",end=' ',file=f)
  assert last==im.height
  print('\n',file=f)
  for label,rows in [('Half-size guides',guides),('Native details',details)]:
   print(label,end=' ',file=f)
   for w in rows:
    if w['scan']!=r['scan']:continue
    box=tuple(int(w[k]) for k in ('x0','y0','x1','y1'))
    if rows is details:assert ImageChops.difference(Image.open(w['crop']),im.crop(box)).getbbox() is None
    print(f"[{Path(w['crop']).stem}]({w['crop']})",end=' ',file=f)
   print('\n',file=f)
print('Verified',len(views),'native strips and',len(details),'details, full tiling')
