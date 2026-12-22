"""Reproduce the neutral reader's crop and enlargements from the supplied Ghent scan."""
from pathlib import Path
from PIL import Image, ImageDraw

out = Path(__file__).resolve().parent
with Image.open(out / '../../cases/ghent/originals/148full.jpg') as source:
    top = source.crop((1150,420,3400,835))
top.save(out / 'top.png')


def enlarged(x, y, width, height, scale):
    crop = top.crop((x-1150, y-420, x+width-1150, y+height-420))
    return crop.resize((width*scale, height*scale))


columns = ((1290,1970), (1930,2620), (2580,3220))
for i, (y,z) in enumerate(((501,596), (573,695), (645,752), (730,825))):
    for j, (x,w) in enumerate(columns if i < 3 else ((1290,1800),)):
        piece = enlarged(x,y,w-x,z-y,3)
        frame = Image.new('RGB',(piece.width, piece.height+26),'#cccccc')
        frame.paste(piece,(0,26))
        draw = ImageDraw.Draw(frame)
        for t in range(x,w,10):
            k = (t-x)*3
            draw.line((k,19 if t%50 else 14,k,25),fill='black')
            if t%50==0:
                draw.text((k,0),str(t),fill='black')
        frame.save(out / f'l{i+1}{j}.png')

tiles = [(2060,509),(2917,505),(1299,600),(1460,593),
         (1580,590),(1614,649),(2355,636),(2482,628),
         (2979,626),(1683,724),(2556,500),(2735,500)]
frame = Image.new('RGB',(4*400,3*400),'#cccccc')
for i,(x,y) in enumerate(tiles):
    pos = ((i%4)*400,i//4*400)
    frame.paste(enlarged(x,y,80,80,5),pos)
    ImageDraw.Draw(frame).text(pos,f'x{x} y{y}',fill='black')
frame.save(out / 'details.png')

words = [(1300,520,490,105),(1760,510,410,96),(2520,490,559,97),
         (1460,582,510,105),(2110,548,515,100),(2840,550,357,95),
         (1450,650,415,95),(1960,636,615,90),(2820,627,332,105)]
for i,box in enumerate(words):
    enlarged(*box,4).save(out / f'w{i}.png')
