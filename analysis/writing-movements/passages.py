from pathlib import Path
import csv
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[2]
pages={r['yale_label']:r for r in csv.DictReader(open(root/'index.csv'))}
def page(f):return Image.open(root/pages[f]['file'])
def ruler(im,x,y,s=100):
 w,h=im.size
 a=Image.new('RGB',(w+40,h+22),'white');a.paste(im,(40,22));d=ImageDraw.Draw(a)
 for i in range(-x%s,w,s):
  d.text((40+i,0),str(x+i),'black');d.line((40+i,15,40+i,21),'black')
 for j in range(-y%s,h,s):
  d.text((0,22+j),str(y+j),'black');d.line((32,22+j,39,22+j),'black')
 return a
boxes={"81r":(290,530,2010,1090),'26r':(200,135,2400,825),'47r':(150,300,2150,1060),'80r':(90,70,2400,760),'106r':(100,120,2430,590)}
if __name__=='__main__':
 for f,b in boxes.items():
  ruler(page(f).crop(b),*b[:2]).save(f+'.png')
