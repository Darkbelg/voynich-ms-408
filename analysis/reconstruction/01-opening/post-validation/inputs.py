import csv,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
root=Path('../../../..')
S={7,8,21,22,33,34,59,60}
def read(p,sep=','):
 with open(p) as f:return list(csv.DictReader(f,delimiter=sep))
def write(p,h,rows,sep=','):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=sep,lineterminator='\n');w.writerow(h.split());w.writerows(rows)
pairs=[r for r in read('../../coordination/post-validation-pairs.csv') if int(r['first']) in S and int(r['second']) in S]
nav=[r for r in read('../../coordination/post-validation-navigation.csv') if int(r['scan']) in S]
idx={int(r['order']):r for r in read(root/'index.csv') if int(r['order']) in S}
if __name__=='__main__':print(pairs,nav,idx,sep='\n')
