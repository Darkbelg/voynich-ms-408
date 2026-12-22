import csv,sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R={r['id']:r for r in csv.DictReader(open('./analysis/herbal-index/plants.tsv'),delimiter='\t')}
out,cols,cell,*ids=sys.argv[1:]; cols=int(cols);cell=int(cell)
ims=[]
for i in ids:
    if '/' in i: p=i; box=''
    else: p='./'+R[i]['image']; box=R[i]['box']
    im=Image.open(p).convert('RGB')
    if box:
        b=[int(float(v)) for v in box.split(',')]; im=im.crop(b)
    s=min(cell/im.width,cell*1.25/im.height); im=im.resize((int(im.width*s),int(im.height*s)))
    ims.append((i.split('/')[-1],im))
rows=(len(ims)+cols-1)//cols; H=int(cell*1.25)+22
S=Image.new('RGB',(cols*cell,rows*H),'white');d=ImageDraw.Draw(S)
for n,(i,im) in enumerate(ims):
    x,y=n%cols*cell,n//cols*H; S.paste(im,(x,y+20)); d.text((x+4,y+4),i,fill='red')
S.save(f'./analysis/claim-review/packets/work/a-50/{out}.jpg',quality=88); print(S.size)
