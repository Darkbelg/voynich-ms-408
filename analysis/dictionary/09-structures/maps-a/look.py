"""python3 look.py SCAN [x0 y0 x1 y1 [clockwise [width [plain]]]] creates raw/SCAN.jpg; prints intersecting IDs and bounds on crops."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv,sys
D=Path(__file__).resolve().parent
def read(n):
 assert 1<=n<=118 and n not in (*range(37,43),*range(83,89))
 with open(D.parents[3]/'index.csv') as f: r=next(i for i in csv.DictReader(f) if int(i['order'])==n)
 with open(D.parents[1]/'08-concordance/mapping/groups.csv') as f: boxes={i['box']:tuple(int(i[k]) for k in ('x0','y0','x1','y1')) for i in csv.DictReader(f) if int(i['scan'])==n}
 return Image.open(D.parents[3]/r['file']),boxes
def look(n,*args):
 im,boxes=read(n)
 x,y,X,Y=args[:4] or (0,0,*im.size)
 turn,w,plain=(list(args[4:])+[0,1050,0][len(args[4:]):])
 im=im.crop((x,y,X,Y)).convert('RGB')
 print(n,(x,y,X,Y),turn)
 d=ImageDraw.Draw(im);font=ImageFont.truetype('/Library/Fonts/Arial Unicode.ttf',16)
 for b,(a,c,e,f) in boxes.items():
  if a>=X or e<=x or c>=Y or f<=y:continue
  if args: print(b,a,c,e,f)
  if plain:continue
  d.rectangle((a-x,c-y,e-1-x,f-1-y),outline='#007ecc' if b[0]!='M' else '#ca1763',width=2 if args else 3)
  if args:d.text((a-x,c-y-18),b,font=font,fill='#00479e')
 im=im.rotate(-turn,expand=True)
 im.thumbnail((w,2200),Image.Resampling.LANCZOS)
 im.save(D/'raw'/f'{n}.jpg',quality=92)
if __name__=='__main__':look(*map(int,sys.argv[1:]))
