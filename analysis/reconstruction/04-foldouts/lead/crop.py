import csv
from PIL import Image
files={int(r['order']):'../../../'+r['file'] for r in csv.DictReader(open('sources/index.csv'))}
def crop(n,*box):
 with Image.open(files[n]) as im:
  im.crop(box).convert('RGB').save('lead/'+str(n)+'_'+'_'.join(map(str,box))+'.png')
if __name__=='__main__':
 import sys
 crop(*map(int,sys.argv[1:]))
