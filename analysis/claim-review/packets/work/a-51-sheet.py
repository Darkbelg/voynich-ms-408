import csv,sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R='./'
P={r['id']:r for r in csv.DictReader(open(R+'analysis/herbal-index/plants.tsv'),delimiter='\t')}
out=sys.argv[1]; H=int(sys.argv[2]); ims=[]
for i in sys.argv[3:]:
    r=P[i]; im=Image.open(R+r['image']).convert('RGB')
    if r['box']:
        b=[float(x) for x in r['box'].split(',')]; im=im.crop(tuple(map(int,b)))
    w=min(int(im.width*H/im.height),int(H*1.1)); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    c=Image.new('RGB',(w,H+22),'white'); c.paste(im,(0,22)); ImageDraw.Draw(c).text((3,4),i,fill='black'); ims.append(c)
W=sum(c.width+6 for c in ims); s=Image.new('RGB',(W,H+22),'white'); x=0
for c in ims: s.paste(c,(x,0)); x+=c.width+6
s.save(R+'analysis/claim-review/packets/work/'+out,quality=88); print(out,s.size)
