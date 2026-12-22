import math
CX,CY=1240,1744
# strip, x, y, kind, colour, sure
L='single line';B='painted ray';T='tube-like band'
br='brown ink'
I=[]
def a(s,x,y,k=L,c=br,f='clear',e='neither'): I.append(((s*60-3+x/26)%360,900-y/1.6,k,c,f,e))
a(0,245,180);a(0,305,175,B,'blue');a(0,425,240);a(0,640,240);a(0,905,275);a(0,1145,240)
a(0,1285,190,B,'green');a(0,1335,195,L,'brown ink, only a stub seen, rest would be under the green paint','doubtful');a(0,1485,180)
a(1,95,100,T,'unpainted, brown outline with cross-strokes and dots');a(1,380,130);a(1,595,150);a(1,725,130,B,'blue');a(1,785,140);a(1,985,120);a(1,1110,80,B,'blue');a(1,1215,155);a(1,1415,160);a(1,1645,175)
a(2,285,145);a(2,345,70,B,'green');a(2,480,145);a(2,710,120);a(2,945,100);a(2,1150,80);a(2,1210,40,B,'blue');a(2,1300,75);a(2,1475,90);a(2,1630,50,B,'blue')
a(3,140,95);a(3,343,125);a(3,530,140);a(3,713,145);a(3,775,85,B,'green');a(3,893,165);a(3,1095,195);a(3,1343,155);a(3,1543,165)
a(4,168,190);a(4,365,230);a(4,500,170,B,'blue');a(4,573,230);a(4,780,235);a(4,830,220,B,'blue');a(4,1003,220);a(4,1265,255);a(4,1520,240)
a(5,170,220);a(5,340,178,B,'green');a(5,385,172,L,'brown ink, only a stub seen, rest would be under the green paint','doubtful');a(5,545,110);a(5,718,155);a(5,945,145);a(5,1155,150);a(5,1380,150);a(5,1490,90,B,'blue');a(5,1607,180)
for x,y in [(838,295),(1185,535),(1215,1010),(555,1260),(215,830),(520,340)]:
    X=920+x*640/1500;Y=1420+y*640/1500
    I.append((math.degrees(math.atan2(X-CX,CY-Y))%360,math.hypot(X-CX,Y-CY),'painted point (arm of the small centre star, stays inside the hub)','yellow','clear','neither'))
main=sorted(I[:-6]);star=sorted(I[-6:])
rows=[]
def half(v): return round(v*2)/2
for n,(t,r,k,c,f,e) in enumerate(main+star,1):
    x=CX+r*math.sin(math.radians(t));y=CY-r*math.cos(math.radians(t))
    best=None
    for ri,y0 in enumerate((0,1102,2203),1):
        for ci,x0 in enumerate((0,1233),1):
            u,v=x-x0,y-y0
            if 0<=u<=1560 and 0<=v<=1560:
                m=min(u,v,1560-u,1560-v)
                if best is None or m>best[0]: best=(m,f'r{ri}c{ci}',u/156,v/156)
    h=half(t/30)
    if h==0 or h==12:h=12.0
    H=f'{int(h)}:{"30" if h%1 else "00"}' if h>=1 else '12:30'
    _,ti,u,v=best
    rows.append(f'{n}. {H}, {ti} {round(u*20)/20:.2f} {round(v*20)/20:.2f}, {k}, {c}, {e}, {f}')
from collections import Counter
print(Counter((k,c[:12],f) for _,_,k,c,f,_ in I))
print('\n'.join(rows))
tot='totals: painted rays (straight painted bars) 12-12, of which blue 8 and green 4; painted points (centre star) 6-6; tube-like band 1-1; single lines 42-44; double lines 0-0; writing at outer end 0-0; head or face 0-0; total 61-63'
A=[('Cs290','; '.join(rows)+'; '+tot,'clear','45 ovals on the rim: 42 give one thin line, 1 the hatched tube, 2 only a stub beside green paint. Wavy dividers outside the ovals not counted.'),
('Cs289','with own writing or head: 0 ; at equal steps: no ; some larger or marked differently: yes, 13','clear','Ends meet ovals holding only paint; writing runs between the lines. Different: 12 painted bars, 1 hatched tube. None has writing, so the steps judged are those of the bars.'),
('Cs350','inside the box','clear','Point lies near the middle of the box, on the small centre star.'),
('Cs063','cannot tell || drawn but unclear','doubtful','Face is faint and tilted: one small dark dot with a light curve beside it, and a few fainter specks; no clear eye outline.'),
('Cs183','raised or reaching out','doubtful','One arm stretches down away from the body, hand with spread fingers. The other bends at the elbow and ends at the belly or hip..'),
('Cs260','nothing is drawn under it','clear','Bare parchment around and below the body; no line, cloth or frame touches it.'),
('Cs475','writing on both sides of it in the same line','clear','Further ink runs stand at the same height to the left and to the right of the box.')]
for r in A: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
open('readers/counts/a-c22.tsv','x').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in A))
