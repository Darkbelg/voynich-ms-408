from actions import *
import sys
sys.path.insert(0,str(d.parent/'bull-test'))
from windows import v,window,source
specs=[(134,2190,1555,0,1000,910),(128,2155,2445,0,1140,980),(134,1650,585,0,790,640),(129,700,1270,308,570,246),(133,1040,1230,285,790,580),(134,2190,1545,75,710,540),(128,2225,2470,144,710,540),(134,1650,565,0,570,246),(124,4775,460,0,450,184),(121,4481,765,43,450,184),(123,1511,505,0,450,184),(85,403,1283,0,450,184),(134,2366,1500,75,456,190),(128,2304,2580,144,456,190)]
outs=[]
for i,(scan,x,y,a,w,h) in enumerate(specs,1):
    out=d/('detail%02d.png'%i)
    if not out.exists():window(out,scan,x,y,a,w,h)
    outs.append(dict(image=out.name,scan=scan,x=x,y=y,angle=a,width=w,height=h))
save('details.tsv',outs)
