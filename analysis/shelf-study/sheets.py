"""Small labelled surveys from source images, without transcriptions or plant identifications."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import csv,sys,math
D=Path(__file__).resolve().parent
S=D.parent/'manuscript-shelf'
W=D/'work'
W.mkdir(exist_ok=True)
def rows(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
views={(x['id'],int(x['view'])):S/x['image'] for x in rows(S/'views.tsv')}
def sheet(items,path,width=275,cols=5):
    height=int(width*1.25)
    board=Image.new('RGB',(width*min(cols,len(items)),(height+23)*math.ceil(len(items)/cols)),'#edeae0')
    draw=ImageDraw.Draw(board)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for j,(k,file) in enumerate(items):
        with Image.open(file) as im:
            im.draft('RGB',(width-4,height))
            im.thumbnail((width-4,height))
            x=(j%cols)*width
            y=(j//cols)*(height+23)
            board.paste(im,(x+(width-im.width)//2,y+(height-im.height)//2))
            draw.text((x+5,y+height+1),str(k),fill='black',font=font)
    board.save(path,quality=94)
    print(path,flush=True)
def yale():
    rs=rows(D.parent/'herbal-index/voynich.tsv')
    assert len(rs)==372
    for m in range(0,len(rs),36):
        p=W/f'yale-{m//36+1:02}.jpg'
        if not p.exists():
            sheet([(r['id'],D.parent/'herbal-index/views'/(r['id']+'.jpg')) for r in rs[m:m+36]],p,222,6)
        else:print(p)
if __name__=='__main__':
    if sys.argv[1]=='yale':yale()
    else:
        b=sys.argv[1];lo,hi=map(int,sys.argv[2:4])
        sheet([(i,views[b,i]) for i in range(lo,hi+1)],W/f'{b}-{lo}-{hi}.jpg',*map(int,sys.argv[4:]))
