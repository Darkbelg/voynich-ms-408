from actions import *
import sys,subprocess
sys.path.insert(0,str(d.parent/'bull-test'))
from windows import v,window,source
runs={r['run']:r for b in bands.values() for r in b}
ids=[13015402,12800503,13104601,13003802,13400102,12700904,13104502,13022801,13014802,13400904,13021702,12702303,12901202,13112902,13011301,12700703]
dest=d/'cards'
dest.mkdir(exist_ok=True)
phot=[]
for i,num in enumerate(ids,1):
    r=runs[str(num)]
    x,y,X,Y=map(int,r['box'].split())
    angle=int(r['rotation'])
    cx=(x+X)//2;cy=(y+Y)//2
    if num in [12700904,13022801]:
        cx+=round(math.cos(math.radians(angle))*35)
        cy+=round(math.sin(math.radians(angle))*35)
    window(dest/('%02d.png'%i),int(r['scan']),cx,cy,angle,370,194)
    phot.append(dict(card=i,x=cx,y=cy,**r))
save('cards.tsv',phot)
v('arrayjoin',' '.join(str(f) for f in sorted(dest.glob('*.png'))),d/'packet.jpg','--across',4,'--shim',5)
