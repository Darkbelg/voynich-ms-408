from pathlib import Path
import csv
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
A=D/'../challenge'
rows=list(csv.DictReader(open(A/'selection.tsv'),delimiter='\t'))
pages=list(csv.DictReader(open(D/'../../../../index.csv')))
decoded={(r['card'],r['feature']):r['both'] for r in csv.DictReader(open(A/'decoded.tsv'),delimiter='\t')}
selected=[]
for t in ['1010','1000','0010','0000']:
 selected.extend([r for r in rows if ''.join(decoded[r['card'],z] for z in 'OP')==t][:3])
out=Image.new('RGB',(1350,4*290),'#f8f6ee')
draw=ImageDraw.Draw(out)
for i,r in enumerate(selected):
 u=next(j for j,t in enumerate(['1010','1000','0010','0000']) if ''.join(decoded[r['card'],z] for z in 'OP')==t)
 v=sum(''.join(decoded[q['card'],z] for z in 'OP')==''.join(decoded[r['card'],z] for z in 'OP') for q in selected[:i])
 with Image.open(D/'../../../..'/pages[int(r['scan'])-1]['file']) as im:
  crop=im.crop(tuple(int(r[k])for k in 'x0 y0 x1 y1'.split())).rotate(-int(r['turn']),expand=True)
  out.paste(crop,(450*v,290*u+25));draw.text((450*v,290*u+3),r['scan']+'   '+r['card'],fill='black')
out.save(D/'combinations.png')
