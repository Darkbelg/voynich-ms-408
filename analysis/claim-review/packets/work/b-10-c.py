import sys,glob,os,subprocess
from PIL import Image
F,p,x0,y0,x1,y1,n=sys.argv[1:8]; dpi=int(sys.argv[8]) if len(sys.argv)>8 else 300
W='./analysis/claim-review/packets/work'
subprocess.run(['pdftoppm','-f',p,'-l',p,'-r',str(dpi),F,W+'/b-10-t'],check=True)
f=glob.glob(W+'/b-10-t-*.ppm')[0]
im=Image.open(f); s=dpi/72; print(n,im.width/s,im.height/s)
im=im.crop([int(float(v)*s) for v in (x0,y0,x1,y1)]).convert('RGB'); im.thumbnail((1700,1700)); im.save(f'{W}/b-10-{n}.jpg'); os.remove(f)
