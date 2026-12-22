from PIL import Image, ImageDraw
from pathlib import Path
import random,csv
# Coordinates on a 320 by 340 reference grid. Full width unless noted.
cuts={1:(294,),4:(270,),7:(288,),8:(270,),12:(269,),19:(266,),26:(285,),27:(270,),32:(178,223,320),33:(263,),34:(244,111,208),36:(299,),38:(266,),40:(265,),42:(282,),43:(260,),44:(260,),45:(211,140,258)}
triples=Path('triples.txt').read_text().splitlines()
rng=random.Random(631)
subjects=list(cuts)
rng.shuffle(subjects)
rows=[]
for i,n in enumerate(subjects):
 card='P%02d'%n
 im=Image.open('cards/'+card+'.png')
 y,*x=cuts[n]
 l,r=x or [0,320]
 box=round(l*im.width/320),round(y*im.height/340),round(r*im.width/320),im.height
 low=im.crop(box)
 ImageDraw.Draw(im).rectangle((box[0],box[1],box[2]-1,box[3]-1),'#e1dacf')
 for j,w in enumerate('ef'):
  b=(i+j)%2==0
  rows.append([w,card,'base' if b else 'rest',box,low if b else im,triples[n-1]])
with open('parts.csv','w') as f:
 out=csv.writer(f);out.writerow(['reader','file','card','part','box_card_pixels'])
 for w in 'ef':
  folder=Path('views_'+w);folder.mkdir(exist_ok=True)
  rng.shuffle(rows)
  with open(folder/'options.txt','w') as g:
   for j,(_,card,part,box,pic,opts) in enumerate(r for r in rows if r[0]==w):
    code='K%02d'%j
    pic.save(folder/(code+'.png'))
    o=opts.split();rng.shuffle(o)
    print(code,*o,file=g)
    out.writerow([w,code,card,part,','.join(map(str,box))])
