from PIL import Image,ImageDraw
from pathlib import Path
import sys
def build(pages, n, suffix):
    for start in range(1,594, n*5):
        out=Image.new('RGB',(n*pages,5*(pages*3//2+16)), 'white')
        d=ImageDraw.Draw(out)
        for k in range(min(n*5,594-start)):
            im=Image.open(f'pages/r-{start+k-1:03}.jpg')
            im.thumbnail((pages,pages*3//2))
            x=(k%n)*pages
            y=(k//n)*(pages*3//2+16)
            out.paste(im,(x,y+16))
            d.text((x+1,y),str(start+k),fill="black")
        out.save(f'/tmp/romesheet{suffix}{start}.jpg',quality=92)
if __name__=="__main__":build(205,8,'')
