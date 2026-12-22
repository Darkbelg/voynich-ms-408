"""Form a bounded visual challenge. No text data or reader descriptions on sheets."""
import random,csv,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import os
os.chdir(Path(__file__).resolve().parent.parent)
entries=json.loads(Path('atlas.js').read_text()[12:].rstrip(';\n'))['entries']
pairs=list(csv.DictReader(open('pairs.tsv'),delimiter='\t'))
# Four on f99r, a range of organs and disagreements, and neighbouring 212/213.
cases=[69,73,80,94,110,124,136,161,177,190,201,206,212,213,233,240]
rng=random.Random(408)
rng.shuffle(cases)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
# Keep the visual readers' identities attached to the original ordering.
frozen=[row for row in csv.reader(open('trial/key.tsv'),delimiter='\t')][1:]
proposals=[]
for n,id in enumerate(cases,1):
    pool=[r for r in pairs if r['small']==str(id)]
    prior=sorted((r for r in pool if r['previous'] in ['short','both','one']),key=lambda r:['short','both','one'].index(r['previous']))
    ids=list(dict.fromkeys(r['large'] for r in prior[:2]+pool))[:4]
    rng.shuffle(ids)
    proposals.append([str(n),str(id),*ids])
assert proposals==frozen, 'New candidates would change the earlier readers’ choices'
for n,id,*ids in frozen:
    sheet=Image.new('RGB',(1490,900),'#edece8')
    d=ImageDraw.Draw(sheet)
    src=entries[str(id)]
    for idx,key in enumerate([str(id)]+ids):
        im=Image.open('tiles/'+key+'.jpg')
        e=entries[key]
        if idx and e['basebox'] and src['base'] and not (src['head'] or src['blade']):
            l,t,r,b=e['basebox']
            im=im.crop((max(0,int((l-6)*im.width/100)),max(0,int((t-5)*im.height/100)),min(im.width,int((r+6)*im.width/100)),min(im.height,int((b+5)*im.height/100))))
        x=0 if not idx else 452+((idx-1)%2)*516
        y=0 if not idx else (idx-1)//2*450
        w,h=(442,850) if not idx else (510,407)
        im.thumbnail((w,h))
        sheet.paste(im,(x+(w-im.width)//2,y+32+(h-im.height)//2))
        d.text((x+15,y+4),'ABCD'[idx-1] if idx else 'Study '+str(n),font=font,fill='black')
    sheet.save('trial/'+str(n)+'.jpg',quality=93)
