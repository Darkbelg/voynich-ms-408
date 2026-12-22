"""Recreate the comparison strips and test the centre independently of the curls."""
import sys,os,math
from pathlib import Path
from itertools import product
os.chdir(Path(__file__).resolve().parent)
sys.path.insert(0,'../survey')
from plates import plate, v, b64encode
os.chdir('../words')
plate('moon','Testing the same inscription near four faces',[
(158,"85v–86r · Beside the disk",1337,6335,40),
(123,"68r · Upper left, below the chin",1238,891),
(123,"68r · Lower left, above the face",1190,2471),
(123,"68r · Upper middle, on the rim",3685,1001,240),
(123,"68r · Lower middle, above the face",3492,2414),
(123,"68r · In the text above the pictures",4225,490)],2,298,140,1.7)
plate('bulls','Trying the same name above the two bulls',[(130,'71v · First bull',1420,1260),(130,'72r · Second bull',3220,1210)],2,522,377,1)


# The points are the published visual estimates in ../region/garda/README.md
# and ../README.md. They preceded this test. No fitting to the inner dots.
rim=[(1207,6345),(1275,6370),(1312,6437),(1284,6526),(1209,6553),(1140,6521),(1112,6442),(1150,6377)]
inner=[(1192,6413),(1173,6467),(1227,6474)]
def centre(points):
    mx,my=[sum(c)/len(c) for c in zip(*points)]
    xx=xy=yy=xz=yz=0.
    for a,b in points:
        x,y=a-mx,b-my
        z=(x*x+y*y)/2
        xx+=x*x
        xy+=x*y
        yy+=y*y
        xz+=x*z
        yz+=y*z
    det=xx*yy-xy**2
    return mx+(xz*yy-yz*xy)/det,my+(yz*xx-xz*xy)/det
def gaps(center,pts):
    a,b=center
    angles=[math.degrees(math.atan2(x-a,b-y))%360 for x,y in pts]
    return [(angles[i]-angles[(i+1)%3])%360 for i in range(3)]
def corner(pts):
    (x,y),(a,b),(m,n)=pts
    return math.degrees(math.acos(((x-a)*(m-a)+(y-b)*(n-b))/(math.hypot(x-a,y-b)*math.hypot(m-a,n-b))))
c=centre(rim)
print('fitted',c, gaps(c,inner))
print('visual',gaps((1210,6448),inner))
print('bend measured at the elbow',corner(inner))
variants=[centre(rim[:i]+rim[i+1:]) for i in range(8)]
print('dropping one rim group',[(min(t),max(t)) for t in zip(*(gaps(p,inner) for p in variants))])
tests=[]
for a,b,d,e,f,g in product([-3,0,3],repeat=6):
    pts=[(x+u,y+v) for (x,y),(u,v) in zip(inner,[(a,b),(d,e),(f,g)])]
    tests.append(gaps(c,pts))
print('varying all inner coordinates by up to 3 pixels at fixed centre',[(min(t),max(t)) for t in zip(*tests)])
def p(x,y):
    return ((x-1060)*1.5+483,(y-6310)*1.5+60)
def line(a,b,style):
    return f'<path d="M {p(*a)[0]} {p(*a)[1]} L {p(*b)[0]} {p(*b)[1]}" {style}/>'
def point(pos,r,style):
    return f'<circle cx="{p(*pos)[0]}" cy="{p(*pos)[1]}" r="{r}" {style}/>'
def label(x,y,t,size=17,fill="#183b44"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}">{t}</text>'
disk=b64encode(Path("views/disk.png").read_bytes()).decode('ascii')
svg=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="950" height="510" font-family="DejaVu Sans"><rect width="100%" height="100%" fill="#faf8f3"/>',
label(24,38,'Ink on the foldout',24),label(495,38,'Angles from the fitted centre',24),
f'<image x="24" y="60" width="436.5" height="411" xlink:href="data:image/png;base64,{disk}"/>']
radius=sum(math.dist(c,q) for q in rim)/8
svg.append(point(c,radius*1.5,'fill="#f3ede3" stroke="#afa597" stroke-width="1.5"'))
for q in rim:
    svg.append(point(q,4.7,'fill="#918677"'))
for q in inner:
    r=[a+2.68*(u-a) for a,u in zip(c,q)]
    svg.append(line(c,r,'stroke="#a4482a" stroke-width="2.3" stroke-dasharray="6 4"'))
for a,b in zip(inner,inner[1:]):
    svg.append(line(a,b,'stroke="#473426" stroke-width="3"'))
for q in inner:
    svg.append(point(q,7.5,'fill="#faf8f3" stroke="#473426" stroke-width="3"'))
svg.extend([point(c,4.6,'fill="#a4482a"'),label(588,235,'82°',22),label(635,377,'98°',22),label(774,232,'180°',22),label(24,495,'Yale 1006231  ·  unturned detail',16),label(491,495,'Dashed rays are measurements added for this test.',16,'#a4482a'),'</svg>'])
Path('views/test.svg').write_text(''.join(svg))
v('svgload','views/test.svg','views/test.png')

