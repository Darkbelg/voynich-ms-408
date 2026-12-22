"""Generate the post-score views from the original packet pixels and TIFF regions."""
from sample import *
from PIL import ImageFont
from io import BytesIO
import base64,json
rows=[r for r in read('score/contrasts.csv') if r['run']=='primary']
summary=read('score/summary.csv')[0]
def example(row):
    # Put pairs preferred by the drawings on successive rows.
    ids='acbd' if float(row['picture_D'])>0 else 'adbc'
    return [row['folio_'+i] for i in ids]
examples=[example(max(rows,key=lambda r:float(r['product']))),example(min(rows,key=lambda r:float(r['product'])))]
# Extra illustration of the pair with the highest cross-sheet picture score
# involving f3r, also the most negative contrast using raw scores.
examples.append(example(next(r for r in rows if (r['i'],r['j'])==('A3','C3'))))
key={r['folio']:r for r in read('keys/pages.csv')}
def extract(channel,folder,w):
    ids=[r['id'] for r in read('packets/'+folder+'/cards.csv')]
    recovered={}
    for board in range(1,4):
        im=Image.open('packets/'+folder+'/board'+str(board)+'.png')
        for j in range((im.height//305)*2):
            x=(w+36)*(j%2)+15;y=305*(j//2)+38
            recovered[ids.pop(0)]=im.crop((x,y,x+w,y+250))
    assert not ids
    return {n:recovered[key[n][channel]] for n in key}
A=extract('picture','alpha',520)
B=extract('writing','beta',450)
gallery={}
for k,ex in enumerate(examples):
    out=Image.new('RGB',(1180,1200),'white')
    d=ImageDraw.Draw(out)
    d.text((144,18),'Lower drawing',font_size=27,fill='#35444f')
    d.text((715,18),'Opening writing',font_size=27,fill='#35444f')
    for j,n in enumerate(ex):
        r=key[n];y=65+282*j
        if j==2:d.line((10,y-15,1170,y-15),fill='#95a4a8',width=3)
        d.text((15,y+102),'f'+n+'r',font_size=32,fill='#223844')
        gallery[n]=[]
        with Image.open(R/r['file']) as original:
            for img,x,fields in [(A[n],136,'pl pt pr pb'),(B[n],714,'tx ty tr tb')]:
                buf=BytesIO();img.save(buf,'PNG')
                gallery[n].append('data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode())
                patch=original.crop(tuple(int(r[f]) for f in fields.split())).convert('RGB')
                patch.thumbnail((img.width,250),Image.Resampling.LANCZOS)
                out.paste(patch,(x+(img.width-patch.width)//2,y+(250-patch.height)//2))
    out.save(['agreement.jpg','disagreement.jpg','similar-roots.jpg'][k],quality=96)
data=dict(counts=[int(summary[k]) for k in ('positive','negative','zero')], examples=examples, gallery=gallery)
Path('comparison.html').write_text(Path('setup/comparison.template').read_text().replace('DATA_JSON',json.dumps(data)))
print(data['counts'],examples)
