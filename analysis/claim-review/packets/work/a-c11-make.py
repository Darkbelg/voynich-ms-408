import math
def half(v): return f'{round(v*2)/2:.1f}'
def table(view,A,tiles,figs,k):
    out=[];ang={1:[],2:[]}
    for i,(band,t,x,y,star,lab,flag,extra) in enumerate(figs,1):
        ox,oy=tiles[t]; X=ox+x;Y=oy+y
        a=math.degrees(math.atan2(X-A[0],A[1]-Y))%360; ang[band].append(a)
        c=round(a/15)/2%12 or 12
        h=int(c); cs=f'{h}:{"30" if c!=h else "00"}' if c!=.5 else '12:30'
        out.append(f'{i}, band {band}, {cs}, {t} {half(x/156)} {half(y/156)}, {extra+", " if extra else ""}star {star}, writing {lab}, {flag}')
    for b in ang:
        s=sorted(ang[b]); print(k,b,[round((s[(j+1)%len(s)]-s[j])%360) for j in range(len(s))],[round(q) for q in s])
    return '; '.join(out)
H='in or touching hand';L='joined by a drawn line';Z='stands apart'
T={'r1c1':(375,398),'r1c2':(1404,398),'r2c1':(375,1411),'r2c2':(1404,1411)}
A=(375+780*2589/1560,398+760*2573/1550)
f=[(1,'r1c2',285,285,H,'two, second right','clear',''),
(1,'r1c2',930,555,L,'one','clear',''),
(1,'r1c2',1265,1130,H,'one','clear',''),
(1,'r2c2',1195,645,L,'one','clear',''),
(1,'r2c2',960,990,L,'one','clear',''),
(1,'r2c2',425,1245,L,'one','clear',''),
(1,'r2c1',895,1165,L,'one','clear',''),
(1,'r2c1',495,820,H,'one','clear',''),
(1,'r1c1',305,1275,H,'two (three if the last is split), second right','doubtful',''),
(1,'r1c1',605,575,L,'more (3 or 4 in a row), second right','clear',''),
(2,'r1c2',275,705,L,'one','clear',''),
(2,'r1c2',780,1100,L,'more (3 in a row; the first two stand close), second right','doubtful',''),
(2,'r2c2',545,750,L,'more (3 in a row), second right','clear',''),
(2,'r2c1',840,580,L,'two, second right','clear',''),
(2,'r1c1',890,900,L,'one','clear','')]
s178=table(0,A,T,f,'128')
note1='Part 1 (upper bodies rising from containers; writing = groups in the space clockwise of the figure, right as seen with its head up): '
def p3(a,b): return f'Part 2: none. Part 3: figures band 0 0-0, band 1 {a}-{a}, band 2 {b}-{b}, wheel {a+b}-{a+b}; stars band 1 {a}-{a}, band 2 {b}-{b}, centre 0-0, all clear; total {a+b}-{a+b}'
s178=note1+s178+'. '+p3(10,5)
T2={'r1c1':(267,355),'r1c2':(1419,355),'r2c1':(267,1524),'r2c2':(1419,1524)}
A2=(267+802*2712/1550,355+765*2729/1560)
g=[(1,'r1c2',465,335,H,'one','clear','crowned'),
(1,'r1c2',710,420,H,'one','clear',''),
(1,'r1c2',1000,645,H,'one','clear',''),
(1,'r1c2',1165,890,H,'one','clear',''),
(1,'r1c2',1270,1205,H,'one','clear',''),
(1,'r2c2',1275,360,H,'one','clear',''),
(1,'r2c2',1195,610,H,'one','clear',''),
(1,'r2c2',1060,895,H,'one','clear',''),
(1,'r2c2',740,1150,H,'one','clear',''),
(1,'r2c2',410,1240,H,'one','clear',''),
(1,'r2c2',130,1235,H,'one','clear',''),
(1,'r2c1',945,1150,H,'one (a looped mark hangs below it)','doubtful',''),
(1,'r2c1',615,910,H,'one','clear',''),
(1,'r2c1',390,610,Z+' by a short space (faint arm points to it)','one','doubtful',''),
(1,'r1c1',290,1400,Z+' by a short space (faint arm points to it)','one','doubtful',''),
(1,'r1c1',345,1020,H,'one','clear',''),
(1,'r1c1',485,740,H,'one','clear',''),
(1,'r1c1',715,490,H,'one','clear',''),
(1,'r1c1',1115,320,H,'one','clear',''),
(1,'r1c1',1350,320,H,'one','clear',''),
(2,'r1c2',315,800,H,'one','clear',''),
(2,'r1c2',590,940,H,'one','clear',''),
(2,'r1c2',775,1420,H,'one','clear','head and hair at the edge of the hole'),
(2,'r2c2',640,555,H,'one','clear',''),
(2,'r2c2',390,705,H,'one','clear',''),
(2,'r2c1',1215,680,H,'one','clear',''),
(2,'r2c1',945,500,H,'one','clear',''),
(2,'r1c1',845,1345,H,'one','clear',''),
(2,'r1c1',910,1050,H,'one','clear',''),
(2,'r1c1',1215,825,H,'one','clear','')]
s313='Part 1 (writing = groups in the space clockwise of the figure): '+table(0,A2,T2,g,'132')+'. '+p3(20,10)
R=[('Cs178',s178,'clear','Counted both ways, 10 outer and 5 inner figures, one star each. Flag clear is for figures and stars; divisions between writing groups are less certain.'),
('Cs413','animals: 1 / human figures: 0 / lifeless objects: 0 || clear','clear','One horned four-legged animal. Also a leafy plant at its mouth, a scalloped ground line with blue below, and one short group of writing.'),
('Cs330','(a) 4; (b) plain feet, paws or hooves; (c) curled back beside the head; (d) short; (e) longer hair or a mane on the neck; (f) no; (g) a plant; (h) only one animal || clear','clear','One foreleg raised against the stem of the plant, three feet on the ground; two curved horns bend backward; short hairs along back of neck.'),
('Cs200','no human figure and no object at the centre || clear','clear','Only the animal, the plant, the ground line and a short group of writing.'),
('Cs137','no such gap || clear','clear','Head to head, outer spacing about 23 to 47 degrees, usual 34; inner about 49 to 84, usual 78. None reaches twice the usual.'),
('Cs428','A','clear','-'),('Cs075','A','clear','-'),
('Cs313',s313,'clear','Counted both ways, 20 outer and 10 inner figures, one star each. The hole touches one inner head but no figure is lost.'),
('Cs001','animals: 0 / human figures: 0 / lifeless objects: 1 || clear','clear','One hanging balance with two pans or buckets, counted as one object; a short group of writing below it.'),
('Cs375','no animal at the centre || clear','clear','Only a balance and a short group of writing.'),
('Cs519','no human figure; (c) one object: a bar or beam with something hanging from each end || clear','clear','A bar hung from an upright frame, with a round bucket-like pan on cords at each end.'),
('Cs051','no such gap || doubtful','doubtful','Widest is band 2, 1:30 to 3:30, about 1.7 times the usual spacing; a star, a short group of writing and the hole lie in it.'),
('Cs273','B','clear','-')]
for r in R: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
open('readers/counts/a-c11.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in R))
