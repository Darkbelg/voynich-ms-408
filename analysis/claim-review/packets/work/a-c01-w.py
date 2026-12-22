import math
H='in or touching its hand'
def table(A,figs):
    out=[]
    for i,(band,t,x,y,star,lab,flag,extra) in enumerate(figs,1):
        ax,ay=A[t]; a=math.degrees(math.atan2(x-ax,ay-y))%360
        h=round(a/15)/2 % 12
        if h<1: h+=12
        c=f"{int(h)}:{'30' if h%1 else '00'}"
        f=lambda v: f"{round(v/156*2)/2:.1f}"
        out.append(f"fig {i}: band {band}, {c}, {t} {f(x)} {f(y)}{', '+extra if extra else ''}, star {star}, writing {lab}, {flag}")
    return '; '.join(out)
C='clear';D='doubtful'
A1={'r1c1':(1071,1089),'r1c2':(448,1089),'r2c1':(1071,429),'r2c2':(448,429)}
w1=table(A1,[(1,'r1c1',1070,290,H,'one',C,''),(1,'r1c2',905,440,H,'one',C,''),(1,'r1c2',1215,810,H,'one',C,''),(1,'r1c2',1255,1215,H,'one',C,''),(1,'r2c2',985,1075,H,'one',C,''),(1,'r2c2',540,1275,H,'one',C,''),(1,'r2c1',560,1080,H,'one',C,''),(1,'r1c1',290,1280,H,'one',C,''),(1,'r1c1',300,750,H,'one',C,''),(1,'r1c1',655,360,H,'one',C,''),
(2,'r1c1',1080,610,H,'one',C,''),(2,'r1c2',930,1020,H,'one',C,''),(2,'r2c2',545,945,H,'one',C,''),(2,'r1c1',600,1280,H,'one',C,''),(2,'r1c1',665,860,H,'one',C,'')])
A2={'r1c1':(1087,1093),'r1c2':(435,1093),'r2c1':(1087,519),'r2c2':(435,519)}
w2=table(A2,[(1,'r1c1',1000,300,H,'one',C,''),(1,'r1c2',820,350,H,'one',C,''),(1,'r1c2',1100,615,H,'one',C,''),(1,'r1c2',1265,970,H,'one',C,''),(1,'r2c2',1220,840,H,'one',C,''),(1,'r2c2',825,1270,H,'two (second left of the first)',D,''),(1,'r2c1',690,1255,H,'more (three or four spaced bits in one slanting line, the others above left of the first)',D,''),(1,'r2c1',320,765,H,'one',C,''),(1,'r1c1',310,880,H,'one',C,''),(1,'r1c1',520,500,H,'one',C,''),
(2,'r1c1',1070,640,H,'one',C,''),(2,'r1c2',820,865,H,'one',C,''),(2,'r2c2',785,850,H,'one',C,''),(2,'r2c1',900,935,H,'one',C,''),(2,'r2c1',630,630,H,'one',C,'part (raised arm cut by the hole)')])
A3={'r1c1':(1105,1410),'r1c2':(493,1410),'r2c1':(1105,415),'r2c2':(493,415)}
w3=table(A3,[(0,'r1c1',310,505,'the nearest star stands apart from it (only its right rays survive beside the rubbed patch; the arm is lost)','one',D,'part'),(0,'r1c1',660,330,H,'one',C,''),(0,'r1c1',1040,260,H,'one',C,''),(0,'r1c1',1310,250,H,'one',C,''),(0,'r1c2',1035,335,H,'one',C,''),
(1,'r1c1',1030,610,H,'one',C,''),(1,'r1c1',1270,620,H,'one',C,''),(1,'r1c2',940,740,H,'one',C,''),(1,'r1c2',1190,990,H,'one',C,''),(1,'r2c2',1285,385,H,'one',C,''),(1,'r2c2',1190,855,'no star (only a brown stain behind the head)','one',D,''),(1,'r2c2',890,1160,H,'one',C,''),(1,'r2c2',465,1250,H,'one',C,''),(1,'r2c1',785,1190,H,'one',C,''),(1,'r2c1',560,1020,H,'one',C,''),(1,'r2c1',430,860,H,'one',C,''),(1,'r2c1',345,650,H,'none',D,''),(1,'r2c1',310,430,H,'one',C,''),(1,'r2c1',325,240,H,'one',C,''),(1,'r1c1',420,985,H,'one',C,''),(1,'r1c1',685,720,H,'one',C,''),
(2,'r1c1',1030,960,H,'one',C,''),(2,'r1c1',1250,970,H,'one',C,''),(2,'r2c2',880,150,'joined to the figure by a drawn line (thin painted line to her chest)','one',C,''),(2,'r2c2',945,500,H,'one',C,''),(2,'r2c2',695,850,H,'one',C,''),(2,'r2c2',400,880,H,'one',C,''),(2,'r2c1',810,775,H,'one',C,''),(2,'r2c1',640,475,H,'one',C,''),(2,'r1c1',800,1070,H,'one',C,'')])
A4={'r1c1':(1255,1371),'r1c2':(308,1371),'r2c1':(1255,189),'r2c2':(308,189)}
w4=table(A4,[(1,'r1c1',1285,305,'the nearest star stands apart from it (faint arm ends short of it)','one',D,''),(1,'r1c2',740,410,H,'one',C,''),(1,'r1c2',1045,650,'the nearest star stands apart from it (arm lost in the rubbed fold)','one',D,'part'),(1,'r1c2',1290,1030,H,'one',C,''),(1,'r2c2',1250,630,H,'one',C,''),(1,'r2c2',780,1150,H,'one',C,''),(1,'r2c2',185,1265,H,'one',C,''),(1,'r2c1',650,1075,'no star','one',C,''),(1,'r2c1',340,710,H,'two (second above the first)',C,''),(1,'r1c1',305,975,H,'one',C,''),(1,'r1c1',555,610,H,'one',C,''),(1,'r1c1',905,380,H,'one',C,''),
(2,'r1c1',1260,610,H,'one',C,''),(2,'r1c2',660,680,H,'one',C,''),(2,'r1c2',905,895,H,'one',D,''),(2,'r1c2',1040,1165,H,'one',D,''),(2,'r2c2',1045,350,'no star','two (second below left of the first)',D,''),(2,'r2c2',750,835,H,'two (second left of the first)',D,''),(2,'r2c1',1030,920,H,'one',C,''),(2,'r2c1',620,605,H,'one',C,''),(2,'r1c1',530,1420,'the nearest star stands apart from it (faint broken strokes between)','one',D,''),(2,'r1c1',620,960,H,'one',C,''),(2,'r1c1',910,680,H,'one',C,''),
(3,'r1c1',1260,925,H,'one',C,''),(3,'r1c2',640,1095,H,'one',C,''),(3,'r2c2',750,285,H,'one',C,''),(3,'r2c2',365,650,H,'one',C,''),(3,'r2c1',940,520,H,'one',C,''),(3,'r1c1',810,1390,H,'one',C,''),(3,'r1c1',960,1030,H,'one',C,'')])
def rc(t,p3): return 'Part 1: '+t+' || Part 2: no star other than the stars of the figures, none at the centre, clear || Part 3: '+p3
R=[]
def r(n,a,s=C,note='-'):
    assert '\t' not in a+note; assert len(note.split())<=30,(n,len(note.split())); R.append((n,a,s,note))
NL='Writing in one line with ordinary small breaks counted as one group. '
r('Cs004',rc(w1,'figures band 0 0-0, band 1 10-10, band 2 5-5, wheel 15-15; stars (all held by figures) band 1 10-10, band 2 5-5, centre 0-0; clear; total 15-15'),C,NL+'Both counts agree.')
r('Cs287','animals: 1; human figures: 0; lifeless objects: 1',C,'One horned animal at a basket; the green ground strip under its feet is not counted as an object.')
an='animal 1: (a) 4; (b) plain feet, paws or hooves; (c) long, pointing forward or outward; (d) long with a tuft at its end; (e) plain; (f) no; (g) a basket, lattice or container; (h) only one animal'
r('Cs417',an,D,'Two long horns rise and sweep back without curling, so (c) is the nearest option; tail end faint, tuft doubtful; other items clear.')
r('Cs176','(a) no human figure; (b) no human figure; (c) a single container',C,'Lattice basket with green contents, narrow below.')
r('Cs458','no such gap',C,'Band 1 steps about 25-45 degrees, band 2 about 50-90 degrees.')
r('Cs016','B');r('Cs172','B')
r('Cs091',rc(w2,'figures band 0 0-0, band 1 10-10, band 2 5-5, wheel 15-15; stars (all held by figures) band 1 10-10, band 2 5-5, centre 0-0; clear; total 15-15'),C,NL+'Both counts agree; the hole beside figure 15 hides nothing countable.')
r('Cs203','animals: 1; human figures: 0; lifeless objects: 1',C,'One red horned animal at a basket; the green ground strip is not counted as an object.')
r('Cs409',an,D,'Two long horns rise and sweep back without curling, so (c) is the nearest option; tail ends in spread strands; other items clear.')
r('Cs304','(a) no human figure; (b) no human figure; (c) a single container',C,'Lattice basket with green contents.')
r('Cs387','no such gap',C,'Band 1 steps about 25-55 degrees, band 2 about 50-100 degrees; crease and hole do not leave a double gap.')
r('Cs445','A');r('Cs151','B')
r('Cs174',rc(w3,'figures band 0 5-5, band 1 16-16, band 2 9-9, wheel 30-30; stars (all belonging to figures) band 0 5-5, band 1 15-15, band 2 9-9, centre 0-0; clear; total 30-30'),C,'Both counts agree. Two round yellowish spots without rays, r1c1 2.8 5.3 and r2c1 2.8 7.3, are not counted as stars.')
r('Cs295','animals: 0; human figures: 2; lifeless objects: 0',C,'Two standing clothed figures facing each other.')
r('Cs099','no animal at the centre')
r('Cs453',"left figure: (a) clothed; (b) one hand another figure's hand, other hand another figure's hand; right figure: (a) clothed; (b) one hand another figure's hand, other hand another figure's hand; (c) no object",C,'Hands of both meet between them; which hand grips which is not fully separable.')
r('Cs435','a gap of clean parchment: band 0 only, from 1:00 clockwise round to 10:30, where no figure stands outside the circle; bands 1 and 2: no such gap',D,'Band 0 is only a row of five over the top; whether its empty remainder counts as a gap is open.')
r('Cs175','same colour and same weight of line',C,'Same brown and similar thin lines; band-1 figure at 11:00 slightly darker.')
r('Cs464','they are drawn across writing or across the circle line',D,'Most feet just end on the circle line; feet at 1:00 overlap line and writing edge, leg at 12:30 meets a tall sign. Which came first is unclear.')
r('Cs270','the same size, within a quarter',C,'Heights about 285-335 pixels in band 0, about 265-310 in band 1.')
r('Cs514','the same, within a quarter',D,'Head distances about 390, 385, 270, 350 pixels above; 375, 360, 240, 305 below. Both rows vary in the same way.')
r('Cs009','B');r('Cs297','B')
r('Cs126',rc(w4,'figures band 0 0-0, band 1 12-12, band 2 11-11, band 3 7-7, wheel 30-30; stars (all belonging to figures) band 1 11-11, band 2 10-10, band 3 7-7, centre 0-0; clear; total 30-30'),C,'Both counts agree. Many stars also have a thin tail line running towards the circle below.')
r('Cs169','animals: 2; human figures: 0; lifeless objects: 0',C,'Two many-legged animals with claws, one green, one red.')
def cr(k,x): return f"animal {k}: (a) 8 thin legs, besides 2 clawed front limbs; (b) a pair of pincers or claws that open like tongs; (c) none; (d) ending in a separate hooked, barbed or swollen tip; (e) divided by lines across it into rings or segments; (f) no; (g) something else"
r('Cs291',cr('1 (upper, green)','')+'; '+cr('2 (lower, red)','')+'; (h) opposite ways, one above the other',D,"Tails end in a fan of lobes, nearest option taken. A thin line runs from one mouth to the other's. Red paint hides most body lines of the lower.")
r('Cs112','no human figure and no object at the centre')
r('Cs168','no such gap',C,'Widest is band 1 between 8:00 and 10:00, about 50 degrees against a usual 30; less than twice.')
r('Cs410','B')
open('readers/counts/a-c01.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(x)+'\n' for x in R))
