"""Randomize single-star cutouts for an order-blind colour check."""
from study import *
from random import Random
import tempfile
rng=Random(408)
allrows=list(read(OUT/'stars.tsv'))
data=[r for r in allrows if int(r['scan']) in TEST]
data+=rng.sample([r for r in allrows if int(r['scan']) in DEV],32)
rng.shuffle(data)
assert len(data)==160
records=[]
with tempfile.TemporaryDirectory(dir=ROOT) as td:
    for panel in range(2):
        paths=[]
        for i,r in enumerate(data[panel*80:panel*80+80]):
            x=round(float(r['x']))-52;y=round(float(r['y']))-52
            out=Path(td)/f'{i}.png'
            subprocess.run(['vips','crop',ROOT.parents[1]/FACES[int(r['scan'])]['file'],out,str(x),str(y),'104','104'],check=True)
            paths.append(str(out))
            records.append(dict(panel=panel+1,tile_row=i//10+1,column=i%10+1,left=x,top=y,**r))
        subprocess.run(['vips','arrayjoin',' '.join(paths),ROOT/f'panel{panel+1}.png','--across','10','--shim','6','--background','245'],check=True)
save(OUT/'shuffle.tsv',records)
