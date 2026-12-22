"""Reproduce the comparison with the saved photographs and the rotated Yale detail."""
from pathlib import Path
from base64 import b64encode
from subprocess import run
from tempfile import TemporaryDirectory
import os

os.chdir(Path(__file__).resolve().parent)
def v(*args):
    run(['vips', *map(str,args)], check=True)

# Left, top, width, height. Each box has the same 2:1 aspect ratio.
tiles = [
    ('Y','Left  ·  curl and dash',39,135,146,73),
    ('093a','paron  ·  93a, 1432 entry',596,99,102,51),
    ('093a','paro(n)  ·  93a, 1437 entry',440,717,96,48),
    ('Y','Left  ·  stepped loop',63,109,200,100),
    ('093a','chon  ·  93a, 1434 entry',559,293,104,52),
    ('092a','per paron  ·  92a',135,60,100,50),
    ('Y','Right  ·  paired stems',505,109,190,95),
    ('103b','la luna  ·  103b',449,71,86,43),
    ('125b','la luna  ·  125b',424,48,100,50),
]
controls = [
    ('093a','chon  ·  93a, 1432 entry',438,63,88,44),
    ('093b','chon  ·  93b, 1441 entry',475,556,88,44),
    ('093b','hom[o]  ·  same line',629,549,100,50),
    ('103b','in quel  ·  103b',561,74,88,44),
    ('103b','Pissis  ·  103b',47,57,94,47),
    ('103b','fusse  ·  103b, line 2',504,72,88,44),
]

def render(tiles,filename,top,foot):
    height = 111+208*(len(tiles)//3)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1032" height="' + str(height) + '" font-family="DejaVu Sans"><rect width="100%" height="100%" fill="#f8f6f0"/>']
    def label(x,y,t,size=20,color='#173e42',weight=400):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{t}</text>')
    label(20,35,top,23,weight=700)
    if filename=='venetian':
        label(356,35,'Michael of Rhodes  ·  Venetian',23,weight=700)
    with TemporaryDirectory() as td:
        path = Path(td)/'box.png'
        for i,(src,caption,x,y,w,h) in enumerate(tiles):
            assert w==2*h
            file = '../views/labels.png' if src == 'Y' else ('../words/' if src == '103b' else '') + 'originals/'+src+'_o.jpg'
            v('crop',file,path,x,y,w,h)
            url = b64encode(path.read_bytes()).decode()
            col=20+336*(i%3)
            row=78+208*(i//3)
            label(col,row-10,caption,19,'#7c412c' if src=='Y' else '#374844')
            svg.append(f'<image x="{col}" y="{row}" width="320" height="160" xlink:href="data:image/png;base64,{url}"/>')
        label(20,height-29,foot,17)
        svg.append('</svg>')
        doc = Path(td)/'plate.svg'
        doc.write_text(''.join(svg))
        v('svgload',doc,f'views/{filename}.png')

render(tiles,'venetian','Voynich  ·  85v–86r','Yale, Beinecke MS 408    /    Museo Galileo, Michael of Rhodes    ·    Details enlarged separately')
render(controls,'controls','Michael of Rhodes  ·  Other readings in the same hand','Museo Galileo, Michael of Rhodes    ·    Detail sizes vary    ·    The edition supplies the letter in brackets')
