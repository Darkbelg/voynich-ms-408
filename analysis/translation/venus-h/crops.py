"""Lossless native Yale crops, with inspection enlargements in the same colour."""
from pathlib import Path
import hashlib,csv
from PIL import Image
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
SOURCES={int(row['order']):row for row in csv.DictReader((ROOT/'index.csv').open())}
VIEWS=[
 (121,'context121',(3100,270,3910,1160),1,0),
 (121,'lines',(3310,512,3790,928),3,0),
 (121,'row1',(3350,525,3760,669),4,0),
 (121,'row2',(3370,627,3760,733),4,0),
 (121,'row3',(3400,708,3730,804),5,0),
 (121,'row4',(3440,788,3650,905),6,0),
 (121,'start',(3358,610,3398,660),10,0),
 (121,'bowl',(3544,545,3600,606),10,0),
 (121,'hook1',(3626,541,3667,608),10,0),
 (121,'crossing',(3454,628,3554,717),10,0),
 (121,'hook2',(3644,636,3686,700),13,0),
 (121,'loop2',(3697,644,3738,715),13,0),
 (121,'hook3',(3664,711,3711,760),13,0),
 (121,'loop4',(3557,830,3607,896),13,0),
 (130,'context130',(6300,1210,7030,1860),1,0),
 (130,'detail130',(6620,1490,6770,1650),5,0),
 (130,'read130',(6620,1490,6770,1650),7,90),
]
if __name__=='__main__':
 for n in (121,130):
  src=SOURCES[n]
  path=ROOT/src['file']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==src['sha256']
  with Image.open(path) as im:
   for which,name,box,factor,angle in VIEWS:
    if which!=n: continue
    pic=im.crop(box)
    if angle: pic=pic.rotate(-angle,expand=True)
    if factor!=1: pic=pic.resize((pic.width*factor,pic.height*factor),Image.Resampling.NEAREST)
    pic.save(D/(name+'.png'))
