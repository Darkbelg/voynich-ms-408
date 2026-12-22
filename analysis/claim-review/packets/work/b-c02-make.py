import math
def h(v): return f"{math.floor(v/156*2+.5)/2:.1f}"
def pl(t,x,y): return f"{t} {h(x)} {h(y)}"
R={}
# panel 1
P=[('A','r1c1',712,805,'right'),('A','r1c2',687,770,'right'),
('B','r1c1',487,1055,'right'),('B','r1c1',915,1145,'right'),('B','r1c1',1220,1205,'right'),('B','r1c2',717,1025,'right'),('B','r1c2',1120,1130,'right'),
('C','r1c1',353,1360,'right'),('C','r1c1',783,1392,'right'),('C','r1c1',1037,1455,'right'),('C','r1c2',668,1333,'right'),('C','r1c2',1127,1372,'right'),('C','r2c2',833,435,'right'),('C','r2c2',1295,440,'right'),
('D','r2c1',422,540,'right'),('D','r2c1',605,578,'right'),('D','r2c1',805,590,'right'),('D','r2c1',1235,590,'right'),('D','r2c1',373,752,'right'),('D','r2c2',565,795,'right'),('D','r2c2',978,768,'right'),
('E','r2c1',568,948,'right'),('E','r2c1',982,918,'right'),('E','r2c1',380,1068,'right'),('E','r2c2',540,1108,'right'),('E','r2c2',940,1104,'right'),
('F','r2c1',945,1197,'right'),('F','r2c1',717,1265,'left'),('F','r2c2',753,1375,'right')]
Q=[('A','r1c1',730,885,0),('A','r1c1',570,952,0),('A','r1c2',987,955,0),
('B','r1c1',417,1060,0),('B','r1c1',670,1097,1),('B','r1c2',837,1067,0),('B','r1c2',1140,1070,0),('B','r1c1',297,1217,0),('B','r1c1',485,1240,1),('B','r1c1',828,1278,1),('B','r1c2',712,1207,1),('B','r1c2',1018,1250,0),('B','r1c2',1252,1200,0),
('C','r1c1',224,1382,0),('C','r1c1',618,1393,0),('C','r1c2',858,1405,1),('C','r1c2',1348,1343,0),('C','r1c1',350,1490,1),('C','r2c1',640,412,1),('C','r2c1',1152,335,-1),('C','r2c2',962,388,0),('C','r2c2',1198,322,0),('C','r2c2',1407,378,0),('C','r2c1',147,475,0),
('D','r2c1',312,572,1),('D','r2c1',588,605,1),('D','r2c1',865,503,0),('D','r2c1',1103,530,1),('D','r2c2',1082,513,1),('D','r2c2',1470,543,0),('D','r2c1',865,660,0),('D','r2c1',175,718,0),('D','r2c1',322,780,1),('D','r2c1',668,800,1),('D','r2c1',1053,757,0),('D','r2c1',1255,695,1),('D','r2c2',1195,680,0),('D','r2c2',1322,647,0),('D','r2c2',1483,712,0),
('E','r2c2',1062,832,1),('E','r2c1',450,893,0),('E','r2c1',1160,903,1),('E','r2c2',1452,903,0),('E','r2c1',225,960,0),('E','r2c1',492,1032,1),('E','r2c1',858,1020,1),('E','r2c1',1393,1033,1),('E','r2c2',1147,1020,1),('E','r2c1',1005,1115,1),('E','r2c2',1367,1112,0),('E','r2c1',330,1147,0),
('F','r2c1',642,1253,1),('F','r2c1',1340,1237,1),('F','r2c1',475,1328,0),('F','r2c1',655,1470,0),('F','r2c2',918,1375,0),('F','r2c2',1080,1410,0),('F','r2c2',1240,1270,0),('F','r2c2',878,1520,0)]
def lst(S,rng):
    o=[];from collections import Counter
    c=Counter()
    for i,(b,t,x,y,r) in enumerate(S,1):
        r={1:'right',-1:'left',0:'none'}.get(r,r); c[b]+=1; c[r]+=1
        o.append(f"{i}. band {b} {pl(t,x,y)} {r} clear")
    print(c,len(S)); n=len(S); k=c['right']+c['left']
    o+=[f"band {b} total {rng.get(b,f'{c[b]}-{c[b]}')}" for b in 'ABCDEF']
    o.append(f"stars with a run beside them total {k}-{k}")
    o.append(f"panel total {n}-{n}")
    return '; '.join(o)
R['Cs124']=(lst(P,{}),'clear','No small or faint extra star found; the run of star 9 also ends near star 10. Star 28 alone has its run on the left.')
R['Cs057']=(lst(Q,{'D':'15-16','E':'11-12'}),'clear','Star 40 lies almost on the D/E edge, just below it. Faint strokes at r2c1 1.0 8.5 make no star. Star 48 also touched from the left.')
off={'r1c1':(4510,0),'r1c2':(5472,0),'r2c1':(4510,1134),'r2c2':(5472,1134),'r3c1':(4510,2268),'r3c2':(5472,2268)}
def clock(t,x,y):
    X=off[t][0]+x-5930;Y=1806-off[t][1]-y
    v=round((math.degrees(math.atan2(X,Y))%360)/30*2)/2
    if v==0: v=12
    if v==.5: v=12.5
    f=int(v); return f"{f}:{'30' if v%1 else '00'}"
L=[('r1c2',910,1005),('r1c2',738,1337),
('r1c2',1412,1297),('r1c2',1277,1345),('r1c2',1487,1475),('r1c2',1337,1480),('r1c2',1212,1480),('r1c2',1085,1475),
('r2c2',1537,482),('r2c2',1380,500),('r2c2',1247,497),('r2c2',1115,508),('r2c2',1005,462,'part doubt'),('r2c2',915,525),('r2c2',797,597),('r2c2',935,645),('r2c2',1015,603,'part'),('r2c2',1155,625),('r2c2',1303,628),('r2c2',1467,642),
('r2c2',1460,1003),('r2c2',1112,1017),('r2c2',1265,1320),
('r2c2',513,1030),('r2c2',632,1170),('r2c2',497,1210),('r2c2',738,1315),('r2c2',605,1382),('r2c2',452,1405),('r2c2',878,1448),('r3c2',745,405),('r3c2',577,447),('r3c2',423,490),('r3c2',945,535),('r3c2',768,622),('r3c2',597,660),('r3c2',420,682),
('r2c1',1085,1120),('r3c1',1020,483),('r2c1',953,1377),('r2c1',697,1403),
('r2c1',430,1157),('r2c1',602,1070),('r2c1',895,895),('r2c1',730,912),('r2c1',558,893),('r2c1',402,957),('r2c1',1055,780),('r2c1',888,750),('r2c1',710,760),('r2c1',547,732),('r2c1',365,770),
('r1c1',452,1298),
('r1c1',1317,1458),('r1c1',1208,1328),('r1c1',1357,1315),('r1c1',1107,1255),('r1c1',1275,1228),('r1c1',1403,1180),('r1c1',1080,1130),('r1c1',1240,1103),('r1c1',1408,1060),('r1c1',957,1060),('r1c1',1145,983),('r1c1',1330,942),('r1c1',842,947),('r1c1',988,882),('r1c1',1167,808),('r1c1',1347,768)]
S=[('r1c1',753,1285),('r1c1',808,1313),('r1c1',717,1330),('r1c1',765,1335),('r1c1',702,1380),('r1c1',755,1378),('r1c1',808,1385)]
print(len(L),len(S)); o=['Part 1']
i=0
for A,s in((L,'large'),(S,'small')):
    for e in A:
        i+=1; ex=e[3] if len(e)>3 else ''
        o.append(f"{i}. {clock(*e[:3])} {pl(*e[:3])} {s}{' '+ex if ex else ''} {'doubtful' if 'doubt' in ex else 'clear'}")
o+=['Part 2',
'a. band of writing 12:00 with a very faint ruled line beside it 12:00 (writing clear, line doubtful)',
'b. band of writing 2:00 with a ruled line 2:00 clear',
'c. band of writing 3:00 with a ruled line 3:00 clear',
'd. band of writing 5:00 with a ruled line 4:30 clear',
'e. band of writing 6:30 with a very faint ruled line beside it 6:00 (writing clear, line doubtful)',
'f. band of writing 8:00 with a ruled line 8:00 clear',
'g. band of writing 9:00 with a faint ruled line 9:00 clear',
'h. band of writing 10:30 with a faint ruled line 10:30 clear',
'i. curved drawn line from the ring round the face to the cluster of small stars 10:00 clear',
'Part 3','bands of writing total 8-8','drawn lines total 7-9','large stars total 68-69','small stars total 7-7','all stars total 75-76']
R['Cs267']=('; '.join(o),'clear','Star 13 lies in the fold; its left side is mostly lost. Short runs beside single stars are not listed as bands.')
R['Cs188']=('all round the rim ; the disc is alike all over','clear','Small curved hooks stand on the whole outer ring; inside only a face, hair and writing, no strip set off by colour.')
R['Cs433']=('none ; a crescent-shaped strip along one side','clear','Broad yellow crescent on the left, edged by a blue strip; a thinner yellow strip also runs along the right side.')
R['Cs268']=('A','clear','A stands well above B.')
R['Cs153']=('none ; the disc is alike all over','doubtful','Blue and plain blocks form a twisted band inside the ring of writing; nothing passes the outer rim. A curled lock or hood edge lies left of the face.')
R['Cs165']=('none ; a crescent-shaped strip along one side','clear','Yellow crescent along the left side of the disc; ring of writing outside it, no rays.')
R['Cs113']=('a round dot without rays','clear','Small reddish-brown spot between the tips of two rays of the star below; no rays of its own.')
R['Cs104']=('it stops, with a clear gap before any other writing','clear','The run begins with a tall sign; blank parchment separates it from the shorter run farther left.')
R['Cs002']=('B','clear','B stands left of A.')
R['Cs010']=('inside the box','clear','A lies between the upper and lower corner marks of B.')
R['Cs092']=('a star of its own, with rays about its own centre','clear','Yellowish centre with rays up, right, down and left; the fold crosses its left side.')
R['Cs007']=('a star of its own, with rays about its own centre','doubtful','Pale yellow centre, one strong ray right, faint strokes up, down and left; the fold has taken much of it.')
R['Cs496']=('two separate stars','clear','Two yellow centres, each with its own rays; one ray of B touches a left ray of A at the fold.')
R['Cs337']=('clearly smaller, half its size or less','clear','Each spans about a third to two fifths of the star at A.')
c=[(677,550),(812,625),(598,662),(706,675),(543,787),(674,785),(820,795)]
r=lambda v:f"{math.floor(v*2+.5)/2:.1f}"
R['Cs363']=('; '.join(f"{i}. {r((x-395.5)/57.5)} {r((y-400.5)/56.2)} clear" for i,(x,y) in enumerate(c,1))+'; total 7-7','clear','Dark blot on the right of star 4 is taken as its filled rays, not as another star.')
R['Cs052']=('a small star-shaped mark with rays or points about a centre','clear','Paler than its neighbours, but a yellow centre with several short rays shows.')
R['Cs026']=('B','clear','B stands left of A.')
R['Cs462']=('A','clear','A stands well above B.')
R['Cs306']=('outside the box','clear','B lies on the ring of writing, up and left of the box.')
order='Cs124 Cs188 Cs433 Cs268 Cs057 Cs153 Cs165 Cs113 Cs104 Cs002 Cs010 Cs267 Cs092 Cs007 Cs496 Cs337 Cs363 Cs052 Cs026 Cs462 Cs306'.split()
for k in order:
    if len(R[k][2].split())>30: print('LONG',k,len(R[k][2].split()))
open('readers/counts/b-c02.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join((k,)+R[k])+'\n' for k in order))
