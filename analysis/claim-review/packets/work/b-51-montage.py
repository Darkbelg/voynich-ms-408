import sys,csv
from pathlib import Path
from PIL import Image,ImageDraw
R=Path('.')
rows={r['id']:r for r in csv.DictReader(open(R/'analysis/herbal-index/plants.tsv'),delimiter='\t')}
out=sys.argv[1]; H=int(sys.argv[2]); ims=[]
for s in sys.argv[3:]:
    whole=s.endswith('+'); i=s.rstrip('+'); r=rows[i]
    im=Image.open(R/r['image']).convert('RGB')
    if r['box'] and not whole: im=im.crop([int(float(v)) for v in r['box'].split(',')])
    k=H/im.height; im=im.resize((int(im.width*k),H),Image.LANCZOS)
    ImageDraw.Draw(im).text((4,4),i,fill=(255,0,0)); ims.append(im)
W=sum(i.width+6 for i in ims); c=Image.new('RGB',(W,H),'white'); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+6
c.save(R/'analysis/claim-review/packets/work'/out,quality=88); print(out,c.size)
