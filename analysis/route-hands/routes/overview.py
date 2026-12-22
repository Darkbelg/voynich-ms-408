from PIL import Image,ImageDraw
from pathlib import Path
src=[next(Path('../../../images').glob(f'*_{f}_*.tif')) for f in ('103r','104v','77r')]+list(map(Path,['../sources/michael/images/092a_o.jpg','../east/0.jpg','../italy/originals/visconti1446_f8.jpg','../italy/originals/venice-000.jpg','derived/riva-000.png','../../historical-controls/sources/excerpt.jpg']))
if __name__=='__main__':
 for j in range(3):
  canvas=Image.new('RGB',(1410,700),'#eeeeee')
  for i,s in enumerate(src[j*3:j*3+3]):
   a=Image.open(s); print(s,a.size)
   a.thumbnail((460,670));canvas.paste(a,(470*i,20))
   ImageDraw.Draw(canvas).text((470*i,2),s.name,fill='black')
  canvas.save('derived/pages'+str(j)+'.jpg',quality=90)
