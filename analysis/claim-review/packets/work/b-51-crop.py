import sys,csv
from PIL import Image
R='./'
rows={r['id']:r for r in csv.DictReader(open(R+'analysis/herbal-index/plants.tsv'),delimiter='\t')}
i,out,*b=sys.argv[1:]; im=Image.open(R+rows[i]['image']).convert('RGB'); W,H=im.size
b=[float(x) for x in b]; im=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H))); s=min(1500/max(im.size),4); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im.save(R+'analysis/claim-review/packets/work/'+out,quality=90); print(out,(W,H),[int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)])
