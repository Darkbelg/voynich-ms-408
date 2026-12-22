"""One photograph per assigned match, with a little context. Follow the coordinates in matches.tsv."""
from plates import *
sheet=None
prev=None
entries=[x for x in csv.DictReader(open(D/'matches.tsv'),delimiter='\t') if (x['star'],x['detail'],x['skip'],x['length'])==('1','variant','any','5')]
for i,row in enumerate(entries):
 s=int(row['scan'])
 if s!=prev:
  im=Image.open(Y[s]);prev=s
 if i%24==0:
  sheet=Image.new('RGB',(1260,12*152),'#f8f6f1')
  draw=ImageDraw.Draw(sheet)
 for j in ('1','2'):
  box=list(map(int,row['box'+j].split(',')))
  l,t,r,b=box
  p=im.crop((l-24,t-12,r+24,b+10)).convert('RGB');p.thumbnail((294,116),Image.Resampling.LANCZOS)
  x=10+(i%2)*630+(int(j)-1)*305;y=(i%24//2)*152
  sheet.paste(p,(x,y+30))
  draw.text((x,y+5),row['first'+j]+' – '+row['last'+j],fill='#163f42',font=ImageFont.truetype('DejaVuSans.ttf',16))
 if i%24==23 or i==len(entries)-1:
  sheet.crop((0,0,1260,(i%24//2+1)*152)).save(D/f'samples-{i//24+1}.jpg',quality=92)
