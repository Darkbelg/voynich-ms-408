from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[2]
ids=list(csv.DictReader((here/'ids.tsv').open(),delimiter='\t'))
index={r['order']:r for r in csv.DictReader((repo/'index.csv').open())}
sources=[r for r in csv.DictReader((repo/'analysis/dictionary/10-review/corpus/sources.csv').open()) if r['order'] in ('175','176','177')]
with (here/'sources.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=sources[0].keys());w.writeheader()
    for r in sources:
        assert all(r[k]==v for k,v in index[r['order']].items())
        assert hashlib.sha256((repo/r['file']).read_bytes()).hexdigest()==r['sha256']
        w.writerow(r)
groups=[[68,69,70,71,72],[73,74,75,76],[77,78],[79],[80,81,82,83],[84,85,86],[87,88,89,90],[91,92,93],[94],[95,96,97,98],[99,100,101,102],[103,104,105],[106,107,108],[109,110,111],[112,113],[114],[115,116,117],[118,119],[120,121,122],[123,124,125],[126,127,128],[129,130]]
if __name__=='__main__':
    byid={int(r['id'][1:]):r for r in ids}
    for r in sources:
        page=r['order']
        im=Image.open(repo/r['file'])
        im.resize((im.width//3,im.height//3)).save(here/(page+'.jpg'),quality=94,subsampling=0)
        for group in groups:
            if byid[group[0]]['scan']!=page: continue
            boxes=[tuple(map(int,byid[i]['box'].split())) for i in group]
            x,y,u,v=zip(*boxes)
            a,b,c,d=max(0,min(x)-92),max(0,min(y)-92),min(im.width,max(u)+92),min(im.height,max(v)+92)
            sample=im.crop((a,b,c,d))
            view=Image.new('RGB',(sample.width,sample.height+28),'white')
            view.paste(sample,(0,28))
            draw=ImageDraw.Draw(view)
            for i,(l,m,t,z) in zip(group,boxes):
                j=(l+t)//2-a
                draw.text((j-10,1),byid[i]['id'],fill='black')
                draw.line((j,17,j,27),fill='black')
            view.save(here/f'{group[0]}.jpg',quality=97,subsampling=0)
