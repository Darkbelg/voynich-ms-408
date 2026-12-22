H=[]
def h(*a): H.append(a)
B='breasts drawn'
F='surface of the coloured field'
# id, tile, place, flags, level, cut, hands, object, sex, sure
h('A1','r1c1 2.0 3.5','','hip',F,'one free (raised), one on own hip','none',B,'clear')
h('A2','r1c1 3.0 3.5','part','waist',F+' and figure A3','one free (raised, just under the first descent), one hidden behind A3','none',B,'clear')
h('A3','r1c1 4.0 3.5','','hip',F,'one on own hip, one hidden','none',B,'doubtful')
h('A4','r1c1 5.0 3.5','part','waist','another figure (A5) and '+F,'one inside falling lines (second descent), one hidden','none',B,'doubtful')
h('A5','r1c1 5.5 3.5','','hip',F,'one on own hip, one on another figure (arm of A6)','none',B,'clear')
h('A6','r1c1 6.5 3.5','','hip',F,'one inside falling lines (foot of third descent), one hidden behind A7','none',B,'doubtful')
h('A7','r1c1 7.5 3.5','','hip',F,'one inside falling lines (fourth descent), one on own hip','none',B,'clear')
h('A8','r1c2 1.5 3.5','','hip',F,'one on another figure (hand or thigh of A9), one hidden','none',B,'doubtful')
h('A9','r1c2 2.0 3.5','','ankle (one leg drawn lying along the surface as far as A10)','another figure (thigh of A10)','one inside falling lines (fifth descent), one on another figure (arm of A8)','none',B,'doubtful')
h('A10','r1c2 3.5 3.5','','knee',F,'one inside falling lines (sixth descent), one inside a strip of wavy lines beside A11 or free','none',B,'doubtful')
h('A11','r1c2 5.5 3.5','','hip',F,'both inside falling lines (sixth and seventh descent)','none',B,'clear')
h('A12','r1c2 7.0 3.5','','hip',F,'both free (hanging, one under the paint)','none',B,'clear')
h('B1','r2c1 3.0 4.0','','knee',F,'one inside a round vessel at the left end, one on own hip','none sure; the yellow patch between arm and flank may be a held object (near end at chest, own groin no)',B,'doubtful')
h('B2','r2c1 5.0 4.5','','knee',F,'one inside a blue-filled basin, one on own side','none',B,'clear')
h('B3','r2c1 6.5 4.0','','knee',F,'one on another figure (back of B2), one free (hanging)','none',B,'clear')
h('B4','r2c1 7.5 4.0','','knee',F,'one on another figure (arm of B3), one free at her side where the arm of B5 meets it','none',B,'doubtful')
h('B5','r2c1 8.5 4.5','','knee','drawn lower edge of the enclosure','both on other figures (hand of B4, forearm or hand of B7)','none',B,'doubtful')
h('B6','r2c1 9.0 4.0','part (above and behind B5)','neck','another figure (B5)','both hidden','none','chest and groin both hidden or cut off','clear')
h('B7','r2c2 2.0 4.5','','knee',F,'one on another figure (hand of B5), one on own hip','none',B,'clear')
h('B8','r2c2 3.0 4.0','','knee',F,'one on another figure (wrist of B7), one on own hip','none',B,'clear')
h('B9','r2c2 3.5 4.0','part (above and behind B8)','neck','another figure (B8)','both hidden (a second body or arm line left of B8 may be hers)','none','chest and groin both hidden or cut off','doubtful')
h('B10','r2c2 4.5 4.0','','knee','drawn lower edge of the enclosure','one inside a red pail, one on own hip','none',B,'clear')
h('C1','r3c1 1.0 3.5','part (half behind C2)','knee','another figure (C2); leg lines fade in the field','both on another figure (long hair and shoulder of C2)','none',B,'doubtful')
h('C2','r3c1 1.5 4.0','','not cut off, the whole body is drawn, two feet with toes','nothing','one holding a small round object or ring, one free','near end away from the body, own groin no',B,'clear')
h('C3','r3c1 2.5 3.0','','hip',F,'one free, one on own hip','none',B,'clear')
h('C4','r3c1 2.5 4.5','','knee',F,'one free, one on own hip','none',B,'clear')
h('C5','r3c1 3.0 3.5','','knee',F,'one free, one on another figure (knee of C7)','none',B,'doubtful')
h('C6','r3c1 3.5 5.5','','knee','drawn lower edge of the enclosure','one on another figure (hip of C4), one on own belly','none',B,'clear')
h('C7','r3c1 4.0 3.5','','knee',F,'one on another figure (arm of C5), one on own hip','none',B,'doubtful')
h('C8','r3c1 5.0 5.5','','knee','drawn lower edge of the enclosure','one free (stops short of C6), one on own hip','none',B,'clear')
h('C9','r3c1 5.0 3.5','','knee',F,'one on another figure (wrist of C7), one on own hip','none',B,'clear')
h('C10','r3c1 5.5 5.5','','knee','drawn lower edge of the enclosure','both free, lowered','none sure; a small dark dotted shape lies between the lowered arms',B,'doubtful')
h('C11','r3c1 6.5 5.0','part (behind C10)','chest','another figure (C10)','both on another figure (shoulder and back of C10)','none','chest and groin both hidden or cut off','doubtful')
assert len(H)==33
lines=['Table: head, tile and place, flag | (a) | (b) | (c) | (d) | (e) | sure']
for i,t,f,p,c,ha,o,s,q in H:
  lines.append(f"{i}, {t}{', '+f if f else ''} | (a) {p} | (b) {c} | (c) {ha} | (d) {o} | (e) {s} | {q}")
def r(g,s): lines.append(s)
r('A','Group A (top green pool): heads 12-12; levels hip 8, waist 2, knee 1, ankle 1; hands on or in something 10-11 (inside falling lines 7-8, on another figure 3), on own body 4, free 4-5, hidden 5; breasts drawn 12, other classes 0 | clear for heads, doubtful for hands')
r('B','Group B (middle green pool): heads 10-10; levels knee 8, neck 2; hands on or in something 9-10 (inside a vessel 3, on another figure 6-7), on own body 5, free 1-2, hidden 4; breasts drawn 8, chest and groin both hidden 2, other classes 0 | clear for heads, doubtful for hands')
r('C','Group C (bottom blue pool): heads 11-11; levels knee 8, hip 1, chest 1, not cut off 1; hands on or in something 9 (on another figure 8, holding a loose object 1), on own body 6, free 7, hidden 0; breasts drawn 10, chest and groin both hidden 1, other classes 0 | clear for heads, doubtful for hands')
lines.append('total 33-33')
A={}
A['Cs035']=('; '.join(lines),'clear','Three pools; counted from the right, then from the left: 12, 10 and 11 both times. Nothing partly human. B6, B9, C1, C11 are partly hidden.')
A['Cs154']=('none of these, with at least one ankle or foot visible','clear','C2 (r3c1) has two feet with toes. A blue paint streak runs beside her calf and stops near the ankle, not starting at skin. A9 perhaps an ankle.')
A['Cs357']=('no figure sits on a seat, stool or bench','clear','All 33 stand, kneel, bend or lie in the three pools; no seat is drawn. The basin at B2 stands in front of her.')
D=[(395,'1st'),(668,'2nd'),(965,'3rd'),(1245,'4th'),(1585,'5th'),(1840,'6th'),(2140,'7th')]
N=['ends in the air between A1 and A2','ends at the raised hand of A4','blue paint, ends at the raised hand of A6','blue paint, ends at the raised hand of A7','runs down over the hand of A9','runs down over the hands of A10 and A11','runs down over the arm of A11']
A['Cs420']=('; '.join(f"{i+1}. x {x} of 2570, {round(x/2570,2)} of the width: {n} (clear)" for i,((x,_),n) in enumerate(zip(D,N)))+'; low total 7, high total 7; total 7-7','clear','Bundles of two or three wavy lines from seven points of the scaled edge. Short straight strokes under the edge and left cone are not counted.')
A['Cs293']=('left of the first descent: A1, heads 1-1, writing yes, only at the far left beside the tub (clear); space 1: A2 and A3, heads 2-2, writing yes (clear); space 2: A4 and A5, heads 2-2, writing yes (clear); space 3: A6 and A7, heads 2-2, writing yes (clear); space 4: A8 and A9, heads 2-2, writing yes (clear); space 5: A10, heads 1-1, writing yes (clear); space 6: A11, heads 1-1, writing yes (clear); right of the last descent: A12, heads 1-1, writing yes (clear); total 12-12','clear','Six spaces between seven descents. Heads numbered as in the recount. Space 1 also has a small low group beside the face of A3.')
S=[
('space 1, upper line',['447-461','465-482','496-532 with a ring above','536-547','552-583 (tall)','572-592','594-617'],[('2|3',.3),('4|5',.11),('5|6',.10),('1|2',.09),('3|4',.09),('6|7',.06)],'clear'),
('space 1, low group standing apart beside the face of A3',['612-627','632-645','650-663'],[('1|2',.1),('2|3',.1)],'clear'),
('space 2',['729-746','760-789 (tall)','784-796','799-821','822-838','858-873','874-893','897-913','916-934'],[('5|6',.4),('1|2',.3),('7|8',.10),('2|3',.07),('3|4',.07),('8|9',.05),('4|5',.03),('6|7',.03)],'clear'),
('space 3 (no tall sign, measured by the highest stroke)',['1010-1029','1028-1044','1052-1063','1068-1077','1082-1097','1118-1133','1139-1153','1165-1196 with a ring above','1199-1217'],[('5|6',.4),('7|8',.25),('2|3',.18),('6|7',.13),('3|4',.10),('4|5',.09),('8|9',.05),('1|2',.02)],'doubtful'),
('space 4',['1291-1305','1299-1351 (tall)','1337-1350','1352-1372','1376-1394','1424-1442','1446-1481 (tall)','1469-1484','1489-1507'],[('5|6',.5),('2|3',.15),('1|2',.13),('6|7',.10),('7|8',.10),('8|9',.09),('4|5',.08),('3|4',.05)],'clear'),
('space 5',['1678-1693','1696-1721 (tall)','1717-1731','1737-1750','1754-1783 with a hook above','1789-1805'],[('3|4',.12),('5|6',.11),('2|3',.10),('1|2',.09),('4|5',.09)],'doubtful'),
('space 6',['1907-1926','1919-1964 (tall)','1958-1976','1982-1999','2005-2023'],[('3|4',.14),('4|5',.13),('1|2',.11),('2|3',.11)],'doubtful')]
A['Cs120']=('; '.join(f"{n}: {len(g)} groups at x "+', '.join(f"{i+1} = {v}" for i,v in enumerate(g))+'; gaps '+', '.join(f"{a} {b}" for a,b in w)+f" ({q})" for n,g,w,q in S)+'; group standing lower than the rest: the low group of space 1; spaces 2 and 4 also step down slightly after their widest gap','doubtful','x in original pixels; gaps measured near the base, tails left out. Clearly wide gaps: spaces 1 and 4 one, 2 and 3 two, 5 and 6 none.')
A['Cs517']=('some do','doubtful','Taking runs split at wide gaps: spaces 1, 2, 3 and 5 roughly above heads; over A8 and A11 the run lies more than half a head to the left.')
A['Cs083']=('the fingers are drawn inside the outline of the object','doubtful','The fingers of B10 end in the mouth of the red pail between two blue patches, just at the top edge of the red.')
A['Cs136']=('the fingers are drawn inside the outline of the object','clear','The fingers of B2 lie over the blue surface, inside the inner line of the basin rim.')
A['Cs283']=('nothing: the hand is free','doubtful','The front arm hangs down and fades without touching anything; a second lowered hand ends above the pool edge. Little blue there; a dark dotted shape lies between.')
A['Cs060']=('writing only to its right: it begins its line','clear','The box stands at the left margin of the text block; the line goes on to the right.')
A['Cs029']=('B','clear','B is in the first line under the top pool, A in the second block of text.')
A['Cs397']=('writing only to its left: it ends its line','clear','The box is the last run at the right end of its line; bare page to the right.')
A['Cs167']=('B','clear','B lies near the middle of the page, A near the right margin.')
o='Cs035 Cs154 Cs357 Cs420 Cs293 Cs120 Cs517 Cs083 Cs136 Cs283 Cs060 Cs029 Cs397 Cs167'.split()
with open('readers/counts/b-c05.tsv','w') as f:
  f.write('n\tanswer\tsure\tnote\n')
  for n in o:
    a,s,t=A[n]; 
    if len(t.split())>30: print(n,len(t.split()))
    f.write('\t'.join((n,a,s,t))+'\n')
