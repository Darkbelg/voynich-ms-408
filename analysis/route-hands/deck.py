from PIL import Image,ImageDraw
from pathlib import Path
import csv
rows=[
 ('../historical-controls/blind/B.png',(0,0,800,102)),
 ('blind/A.png',(212,15,945,185)),
 ('sources/michael/images/092a_o.jpg',(36,48,703,161)),
 ('east/cairo-rows.png',None),
 ('italy/excerpts/cipher.png',None),
 ('../historical-controls/blind/A.png',(36,130,870,393)),
 ('blind/E.png',(316,119,945,332)),
 ('italy/excerpts/rows.png',None)]
out=Image.new('RGB',(890,8*192),'#eeeeee');d=ImageDraw.Draw(out)
with open('deck.csv','w') as f:
 w=csv.writer(f);w.writerow(['card','local','box','scale'])
 for j,(p,box) in enumerate(rows):
    a=Image.open(p)
    if box:a=a.crop(box)
    scale=min(805/a.width,176/a.height)
    a=a.resize((round(a.width*scale),round(a.height*scale)))
    out.paste(a,(60+(814-a.width)//2,j*192+(192-a.height)//2));d.text((20,j*192+92),str(j+1),fill='#111')
    w.writerow([j+1,p,box,scale])
out.save('blind/hands.png')
