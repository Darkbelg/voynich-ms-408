from PIL import Image
import sys,csv
for s in sys.argv[1:]:
 n,*b=map(int,s.split('_'))
 f=next(r[3] for r in csv.reader(open('../../../../../index.csv')) if r[0]==str(n))
 im=Image.open('../../../../../'+f)
 if b:im=im.crop(b)
 else:im.thumbnail((750,950))
 im.save(s+'.png')
