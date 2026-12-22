from PIL import Image
import csv,sys
root='../../../../../../'
p=[r for r in csv.DictReader(open(root+'inventory/panels.csv')) if 201<=int(r['scan'])<=213]
d={int(r['order']):r['file'] for r in csv.DictReader(open(root+'index.csv')) if 201<=int(r['order'])<=213}
for arg in sys.argv[1:]:
 n=int(arg);assert any(r['file']==d[n] for r in p)
 im=Image.open(root+d[n]);w,h=im.size
 a=im.copy();a.thumbnail((950,500));a.save(arg+'c.png')
 im.crop((0,0,w,min(h,1300))).save(arg+'.png')
