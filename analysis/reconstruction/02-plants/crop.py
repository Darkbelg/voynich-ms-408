import sys,csv
from PIL import Image
s,x,y,X,Y=map(int,sys.argv[1:6])
r=next(row for row in csv.DictReader(open('sources.csv')) if int(row['order'])==s)
with Image.open('../../../'+r['file']) as im:
    assert 0<=x<X<=im.width and 0<=y<Y<=im.height
    im.crop((x,y,X,Y)).save(sys.argv[6])
