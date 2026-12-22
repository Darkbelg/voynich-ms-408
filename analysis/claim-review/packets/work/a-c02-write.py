import math
from collections import Counter
h=lambda v:f'{round(v/1560*20)/2:.1f}'
OFF1={'r1c1':(0,0),'r1c2':(890,0),'r2c1':(0,1134),'r2c2':(890,1134)}
OFF2={'r1c1':(2450,0),'r1c2':(2950,0),'r2c1':(2450,1134),'r2c2':(2950,1134),'r3c2':(2950,2268)}
OFF3={f'r{r+1}c{c+1}':(x,y) for r,y in enumerate((0,1134,2268)) for c,x in enumerate((4510,5472,6433))}
def band(y): return 'ABCDEF'[sum(y>=b for b in (999,1299,1623,1958.5,2301))]
def panel(st,off,edge):
    out=[];n=Counter();run=0
    for i,(t,x,y,r,*d) in enumerate(st,1):
        b=band(off[t][1]+y);n[b]+=1;run+=r!='none'
        out.append(f"{i}. {t} {h(x)} {h(y)}, run {r}, band {b}, clear"+(f' ({d[0]})' if d else ''))
    print(n,len(st),run)
    rng={b:[n[b],n[b]] for b in 'ABCDEF'}
    for a,b in edge: rng[a][0]-=1; rng[b][1]+=1
    out+=[f'band {b} low {rng[b][0]} high {rng[b][1]}' for b in 'ABCDEF']
    out+=[f'stars with a run beside them low {run} high {run}',f'panel total {len(st)}-{len(st)}']
    return '; '.join(out)
R,L,N='right','left','none'
p1=[('r1c1',713,807,R),('r1c2',685,770,R),('r1c1',487,1058,R),('r1c2',715,1030,R),('r1c2',1120,1129,R),('r1c1',915,1145,R),('r1c1',1220,1205,R),
('r1c2',668,1333,R),('r1c1',353,1360,R),('r1c2',1127,1370,R),('r1c1',782,1393,R),('r1c1',1035,1452,R),('r2c2',833,435,R),('r2c2',1296,440,R),
('r2c1',420,542,R),('r2c1',605,577,R),('r2c1',805,590,R),('r2c1',1237,585,R),('r2c1',373,748,R),('r2c2',570,790,R),('r2c2',980,768,R),
('r2c1',568,945,R),('r2c1',980,918,R),('r2c1',380,1068,R),('r2c2',540,1108,R),('r2c2',940,1104,R),('r2c1',945,1195,R),('r2c1',720,1265,L),('r2c2',752,1370,R)]
p2=[('r1c1',732,887,N),('r1c1',570,955,N),('r1c2',987,955,N),
('r1c1',418,1060,N),('r1c1',670,1097,R),('r1c2',838,1067,N),('r1c2',1140,1070,N),('r1c1',298,1217,N),('r1c1',485,1240,R),('r1c1',828,1278,R),('r1c2',710,1203,R),('r1c2',1018,1250,N),('r1c2',1252,1203,N),
('r1c1',223,1383,N),('r1c1',620,1393,N),('r1c2',1345,1343,N),('r1c1',350,1490,R),('r1c2',860,1405,R),('r1c2',650,1467,L),('r1c2',1200,1460,N),('r2c1',640,412,R),('r2c2',962,387,N),('r2c2',1407,378,N),('r2c1',148,475,N,'close above the line between C and D'),
('r2c1',865,505,N),('r2c1',1103,530,R),('r2c2',1082,515,R),('r2c1',312,575,R),('r2c1',588,605,R),('r2c2',1470,543,N),('r2c1',866,660,N),('r2c2',1195,678,N),('r2c2',1322,648,N),('r2c2',1482,710,N),('r2c1',177,717,N),('r2c2',757,697,R),('r2c1',1053,757,N),('r2c1',320,777,R),('r2c1',668,800,R),
('r2c2',1063,832,R,'on the line between D and E, band in doubt'),('r2c1',452,892,N),('r2c2',660,903,R),('r2c2',1455,900,N),('r2c1',223,960,N),('r2c1',492,1033,R),('r2c1',858,1022,R),('r2c2',893,1035,R),('r2c2',1145,1022,R),('r2c1',1003,1115,R),('r2c1',330,1147,N),('r2c2',1368,1112,N),
('r2c1',642,1252,R),('r2c2',840,1237,R),('r2c1',475,1323,N),('r2c2',1240,1270,N),('r2c1',657,1470,N),('r2c2',915,1373,N),('r2c2',1080,1410,N),('r3c2',880,395,N)]
a1=panel(p1,OFF1,[]); a2=panel(p2,OFF2,[('E','D')])
big={'r1c1':[(1347,765),(1165,807),(988,880),(842,945),(1325,940),(1145,980),(955,1060),(1078,1130),(1238,1100),(1407,1060),(1400,1180),(1272,1228),(1107,1250),(1205,1325),(1353,1312),(1315,1455),(453,1295)],
'r1c2':[(908,1008),(737,1340),(1408,1298),(1278,1343),(1085,1475),(1212,1480),(1335,1480),(1485,1475)],
'r2c2':[(993,466,'part, on the fold'),(1115,508),(1243,495),(1378,500),(1533,483),(797,598),(915,525),(936,648),(1012,606,'part, on the fold'),(1155,625),(1303,628),(1465,640),(1110,1015),(1460,1000),(1265,1320),(513,1030),(632,1168),(497,1215),(738,1315),(452,1405),(607,1378),(875,1445)],
'r3c2':[(745,405),(575,448),(422,490),(945,538),(768,622),(597,657),(420,683)],
'r2c1':[(1085,1120),(697,1400),(952,1378),(365,768),(545,728),(710,757),(888,752),(1052,785),(402,957),(558,890),(728,912),(893,893),(600,1070),(432,1155)],
'r3c1':[(1020,483)]}
small=[(753,1283),(720,1330),(806,1313),(765,1337),(701,1380),(752,1380),(808,1383)]
S=[(t,'large',*s) for t,l in big.items() for s in l]+[('r1c1','small',*s) for s in small]
def ang(t,x,y): return math.degrees(math.atan2(OFF3[t][0]+x-5929,1804-(OFF3[t][1]+y)))%360
S.sort(key=lambda s:ang(*((s[0],)+s[2:4])))
def clk(a):
    v=round(a/15)/2%12 or 12
    if v<1: v+=12
    return f'{int(v)}:{"30" if v%1 else "00"}'
o=['Part 1']
for i,s in enumerate(S,1):
    t,c,x,y=s[:4]; o.append(f"{i}. {clk(ang(t,x,y))}, {t} {h(x)} {h(y)}, {c}"+(', '+s[4] if len(s)>4 else '')+', clear')
print(Counter(s[1] for s in S))
A='a band of writing with a faint drawn line along it'
o+=['Part 2']+[f'{q}. {c}, {w}, {f}' for q,c,w,f in [('a','12:00',A+', a little right of 12','clear'),('b','2:00',A,'clear'),('c','3:00',A,'clear'),('d','4:30',A,'clear'),('e','6:30',A,'clear'),('f','8:00',A,'clear'),('g','9:00',A,'clear'),('h','10:00','a curved drawn line without a long band, from the rim round the face to the small stars, a short ink run under it','clear'),('i','10:30',A,'clear')]]
o+=['8 bands of writing, each with a line, and 1 curved line alone; the short ink runs beside single stars do not start at the face and are left out']
o+=['Part 3','large stars low 69 high 69','small stars low 7 high 7','total 76-76']
a3='; '.join(o)
bx=[(678,548),(815,625),(590,665),(705,675),(545,785),(670,788),(815,795)]
g=lambda v,o,w:f'{round((v-o)/w*20)/2:.1f}'
a4='; '.join(f'{i}. {g(x,396,575)} {g(y,400,562)}, clear' for i,(x,y) in enumerate(bx,1))+'; low total 7, high total 7; total 7-7'
rows=[('Cs124',a1,'clear','Counted from the left and from the right, 29 both times; every star has one run beside it.'),
('Cs188','all round the rim || the disc is alike all over','clear','Small hooked marks stand on the rim all the way round; inside only face, hair and writing, no strip set apart.'),
('Cs433','none || a crescent-shaped strip along one side','clear','Yellow crescent on the left with a blue strip along its inner edge; a thin yellow strip also runs on the right. Rim plain.'),
('Cs268','A','clear','A stands far above B.'),
('Cs057',a2,'clear','59 from the left and from the right. Only the band of star 40, on the D/E line, is open.'),
('Cs153','none || the disc is alike all over','doubtful','A twisted band with blue patches surrounds the disc inside the ring, not rays; a double curved line at left has no colour of its own.'),
('Cs165','none || a crescent-shaped strip along one side','clear','Yellow crescent with its own inner outline on the left; ring round it is plain apart from writing.'),
('Cs113','a round dot without rays','clear','Small reddish brown spot between two upper rays of the star, no rays of its own.'),
('Cs104','it stops, with a clear gap before any other writing','clear','The run begins with a tall sign; blank parchment separates it from the shorter run further left.'),
('Cs002','B','clear','B stands well to the left of A.'),
('Cs010','inside the box','clear','The point lies near mid height between the upper and lower corner marks.'),
('Cs267',a3,'clear','Clockwise and anticlockwise both 69 large and 7 small; two large ones are damaged by the fold but keep rays and a yellow centre.'),
('Cs092','a star of its own, with rays about its own centre','clear','Yellow centre on the fold with rays up, right, lower right and left; the left rays touch the neighbour.'),
('Cs007','a star of its own, with rays about its own centre','clear','Yellowish centre on the fold, strong ray to the right, rubbed stubs up, left and down.'),
('Cs496','two separate stars','clear','Each has its own yellow centre and set of rays; only the ray tips touch.'),
('Cs337','clearly smaller, half its size or less','clear','Those in the box are roughly a third as wide as the one at A.'),
('Cs363',a4,'clear','Dark blot right of star 4 looks like its own filled rays, not another star; star 6 is faint but has rays.'),
('Cs052','a small star-shaped mark with rays or points about a centre','clear','Faint, with yellow centre and pale rays on several sides.'),
('Cs026','B','clear','B stands left of A.'),
('Cs462','A','clear','A stands far above B.'),
('Cs306','outside the box','clear','The point is on the outer writing, well left of and above the box.')]
open('readers/counts/a-c02.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in rows))
print(a3);print(a4)
