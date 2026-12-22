from centers import c,rows,Image
from PIL import ImageDraw
import csv
L=[(212,258,397,340),(465,151,648,238),(230,330,421,458),(370,232,505,323),(207,202,326,284),(265,166,396,251),(234,256,387,326),(207,122,376,215),(24,254,207,353),(504,284,753,398),(177,245,404,339),(298,258,538,343)]
ids=['70v2','70v1','71r','71v','72r1','72r2','72r3','72v3','72v2','72v1','73r','73v']
from pathlib import Path
out=Image.new('RGB',(960,4*146),'white'); d=ImageDraw.Draw(out)
with open('labels.csv','w') as f:
 w=csv.writer(f);w.writerow(['card','folio','x0','y0','x1','y1','file','sha256','Yale'])
 for j,i in enumerate([8,3,7,0,9,2,6,11,1,5,10,4]):
    k,x,y=c[i]; x-=340;y-=235
    if i==7:x,y=1930,1810
    a,b,e,g=L[i];box=x+a,y+b,x+e,y+g
    with Image.open('../../'+rows[k-1]['file']) as im:
        im=im.crop(box);im.thumbnail((308,114));im=im.resize((int(im.width*1.25),int(im.height*1.25)),Image.Resampling.NEAREST); im.thumbnail((304,115))
        left=(j%3)*320;top=(j//3)*146
        out.paste(im,(left+(320-im.width)//2,top+22+(115-im.height)//2)); d.text((left+150,top+4),str(j+1),fill='black')
        w.writerow([j+1,ids[i],*box,rows[k-1]['file'],rows[k-1]['sha256'],rows[k-1]['yale_original_url']])
out.save('blind/fragments.png')
