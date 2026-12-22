"""Generate anonymous local comparison sheets from the atlas image crops."""
import csv, json, os, random
from collections import defaultdict
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
os.chdir(Path(__file__).resolve().parent)
atlas=json.loads(Path('../atlas.js').read_text()[12:].strip(' ;\n'))
pool=defaultdict(list)
for row in csv.DictReader(open('../pairs.tsv'),delimiter='\t'):
    pool[row['small']].append(row)
previous={r['id']:r['target'] for f in Path('../../plant-label-index').glob('visual_?.tsv')
          for r in csv.DictReader(open(f),delimiter='\t')}
sheets=Path('sheets')
sheets.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
tick=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def screen(i):
    # All prior two-way leads, four-way choices and annotated pairs.
    rows=pool[i]
    selections=[]
    def add(h):
        if h in atlas['entries'] and h not in selections:selections.append(h)
    for r in rows:
        if r['previous'] in ['short','both']:add(r['large'])
    for _,h,_ in atlas['judgments'].get(i,[]):add(h)
    for key in atlas['points']:
        if key.startswith(i+'/'):add(key.split('/')[1])
    add(previous[i])
    for r in rows:
        if r['previous']=='one' and len(selections)<5:add(r['large'])
    add(rows[0]['large'])
    add(min(rows,key=lambda r:int(r['with_colour_rank']) if r['with_colour_rank']!='-' else 999)['large'])
    for r in rows:
        if len(selections)==7:break
        add(r['large'])
    assert len(selections)==7,(i,selections)
    random.Random(int(i)+4080).shuffle(selections)
    return selections
def page(i,ids):
    W,H=392,516
    sheet=Image.new('RGB',(4*W,2*H),'#eeeae1')
    pen=ImageDraw.Draw(sheet)
    for j,k in enumerate([i]+ids):
        with Image.open('../tiles/'+k+'.jpg') as im:
            im.thumbnail((W-38,H-56))
            x=(j%4)*W+22+(W-30-im.width)//2
            y=(j//4)*H+44+(H-55-im.height)//2
            sheet.paste(im,(x,y))
            ink='#18483A'
            pen.text(((j%4)*W+9,(j//4)*H+2),('Small '+i) if not j else 'ABCDEFG'[j-1],fill=ink,font=font)
            for n in range(11):
                u=x+round(im.width*n/10);v=y+round(im.height*n/10)
                pen.line((u,y-6,u,y-1),fill=ink,width=1)
                pen.line((x-6,v,x-1,v),fill=ink,width=1)
                if n%2==0:
                    pen.text((u,y-7),str(n*10),anchor='mb',fill=ink,font=tick)
                    pen.text((x-7,v),str(n*10),anchor='rm',fill=ink,font=tick)
    sheet.save(sheets/(i+'.jpg'),quality=92)
keys=[]
for j,i in enumerate(sorted(pool,key=int)):
    batch=(j//9+1 if j<108 else 13+(j-108)//8)
    keys.append([f'{batch:02}',i,*screen(i)])
path=Path('key.tsv')
if path.exists():
    assert list(csv.reader(open(path),delimiter='\t'))[1:]==keys,'Preserve frozen comparison letters'
else:
    with open(path,'w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['batch','small',*'ABCDEFG']);out.writerows(keys)
for batch,i,*ids in keys:page(i,ids)
