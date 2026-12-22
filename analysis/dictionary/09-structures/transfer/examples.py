from pathlib import Path
import csv,json
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
A=D/'../../08-concordance'
p=json.loads((A/'atlas.js').read_text()[12:-2])
cases=list(csv.DictReader(open(D/'outcomes.csv')))
chosen=[r for r in cases if r['ok']=='0' or r['conflict']=='1']+[next(r for r in cases if r['ok']=='1' and r['scan']==n and r['flip']==f)for n in ['158','175','176']for f in ['0','180'] if any(r['scan']==n and r['flip']==f and r['ok']=='1' for r in cases)]
out=Image.new('RGB',(1260,230*((len(chosen)+2)//3)),'#f8f6ee')
draw=ImageDraw.Draw(out)
for i,r in enumerate(chosen):
 z=next(z for z in p[int(r['scan'])-1]['regions'] if z['id']==r['zone'])
 im=Image.open(A/z['view'])
 x,y=i%3*420,i//3*230
 out.paste(im,(x+(420-im.width)//2,y+20+(210-im.height)//2))
 txt=f"{r['id']}  {z['id']}    "+('agrees' if r['ok']=='1' else 'reversed')+('  conflict' if r['conflict']=='1' else '')
 draw.text((x+5,y+5),txt,fill='black')
 print(txt, z['b'])
out.save(D/'examples.png')
