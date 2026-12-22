S='surface of the coloured field'; R='drawn rim in front of the body'; BR='breasts drawn'
def row(g,t,fl,a,b,h1,h2,d,e,c): return f"{g} | {t} | {fl} | a {a} | b {b} | c {h1} + {h2} | d {d} | e {e} | {c}"
own='own body/free/hidden'; fig='on another figure'; rim='on the rim or outer edge of a vessel, tube mouth or enclosure'; obj='holding a loose object'
F=lambda *x: '; '.join(x)
h='columns: head | tile and place | flag | a level | b cut by | c image-left hand + image-right hand | d loose object | e sex marks | sure'
c123=F(h,
row('A1','r1c1 4.9 1.4','-','hip',S,own+' (at her hip, just above the ruffle)',obj+' (long pointed oval with a row of ticks, tuft at far end)','nearer end points back along the outstretched arm to the chest, held at own groin no',BR,'doubtful'),
row('B1','r1c2 8.5 1.4','-','knee',S,rim+' (ruffled edge)',own,'none',BR,'doubtful'),
row('C1','r2c1 4.7 2.1','-','knee',R,own,obj+' (small red-painted ring or ball)','away from the body, held at own groin no',BR,'clear'),
row('D1','r2c2 8.5 2.1','-','knee',S,obj+' (string of small loops reaching down to the basin rim)',own,'away from the body, held at own groin no',BR,'doubtful'),
row('E1','r2c1 4.6 7.0','-','hip',R,rim,rim,'none',BR,'clear'),
row('F1','r2c2 8.3 7.4','part','knee','another figure (F2)',fig+' (head of F2)',own,'none',BR,'clear'),
row('F2','r2c2 7.4 8.6','-','not cut off, the whole body is drawn','nothing',rim+' (inside of the tube mouth she lies in)',own+' (bent arm, hand not made out, between her chest and F1)','none',BR,'doubtful'),
row('G1','r3c1 4.1 7.4','part, lying','not cut off, the whole body is drawn','nothing',own,own,'none',BR,'doubtful'),
row('G2','r3c1 4.3 5.9','part','hip','another figure (G1)',fig+' (arm seems to reach down to the head of G1)',own,'none',BR,'doubtful'),
row('G3','r3c1 5.2 6.1','part','knee','another figure (G1)',own,own,'none',BR,'doubtful'),
row('G4','r3c2 1.4 6.8','-','knee','drawn rim in front of the body (lower outline of the pool)',own,own,'none',BR,'clear'),
row('G5','r3c2 7.9 6.8','-','knee',S,own+' (raised behind her)',own+' (just above the pool outline)','none',BR,'clear'),
'GROUPS',
'A heads 1-1, hip 1, hands on or in something 1, breasts 1, clear',
'B heads 1-1, knee 1, hands on or in something 1, breasts 1, clear',
'C heads 1-1, knee 1, hands on or in something 1, breasts 1, clear',
'D heads 1-1, knee 1, hands on or in something 1, breasts 1, doubtful',
'E heads 1-1, hip 1, hands on or in something 2, breasts 1, clear',
'F heads 2-2, knee 1, not cut off 1, hands on or in something 2 (1-3), breasts 2, doubtful',
'G heads 5-5, hip 1, knee 3, not cut off 1, hands on or in something 1 (0-1), breasts 5, doubtful',
'other classes of e: 0 in every group','total 12-12')
A=[('A1','r1c1 3.8 2.5',rim+' (left outline)',own,'clear'),
('A2','r1c1 5.2 2.3',fig+' (behind the arm of A1, at her back)',fig+' (chest of A3)','clear'),
('A3','r1c1 6.4 2.3',fig+' (hip of A2)',own,'clear'),
('A4','r1c1 7.9 2.4',fig+' (arm and back of A3)',own,'clear'),
('A5','r1c2 1.4 2.3',fig+' (arm of A4)',own,'clear'),
('A6','r1c2 2.8 2.4',fig+' (arm of A5)',own,'clear'),
('A7','r1c2 4.0 2.5',fig+' (behind the arm of A6, at her hip)',rim+' (at her own hip where it meets the right outline)','doubtful')]
B=[('B1','r3c1 4.2 3.3',rim+' (left outline)',own,'doubtful'),
('B2','r3c1 5.5 3.5',fig+' (behind the arm of B1, at her back)',own,'clear'),
('B3','r3c1 7.0 3.6',fig+' (wrist of B2)',own,'clear'),
('B4','r3c1 8.6 3.6',fig+' (behind the arm of B3, at her hip)',fig+' (forearm of B5)','clear'),
('B5','r3c2 2.1 3.7',own,own+' (stretched in front of B6)','clear')]
c208=F(h,*[row(g,t,'-','hip',S,x,y,'none',BR,c) for g,t,x,y,c in A+B],
row('B6','r3c2 3.1 3.6','part','waist',R,fig+' (behind the forearm of B5, at her back)',own+' (arm hidden by the outline)','none',BR,'doubtful'),
'GROUPS',
'A heads 7-7, hip 7, hands on or in something 9 (8-9), breasts 7, clear',
'B heads 6-6, hip 5, waist 1, hands on or in something 6 (5-7), breasts 6, clear',
'other classes of e: 0 in both groups','total 13-13')
rows=[
('Cs123',c123,'doubtful','Same 12 both ways. Short thigh stumps called hip. Scaled animal (r2c1 4.8 0.8) and headless limbs on leaves at far left not counted. G legs tangled.'),
('Cs296','none of these, with at least one ankle or foot visible','doubtful','F2 has two bare feet over the rim; blue dabs beside the lower ankle belong to the scaled stream passing behind. G1 and G3 feet tangled.'),
('Cs324','no figure sits on a seat, stool or bench','clear','All stand, lie or sit in basins, tube mouths, ruffled rings or the pool; F2 reclines in a tube mouth.'),
('Cs108','writing only to its right: it begins its line','clear','Bare margin to the left of the box; the line runs on to the right.'),
('Cs347','A','clear','A stands in the top line of writing, B much lower.'),
('Cs208',c208,'clear','Same 13 both ways. Bodies end in green with short thigh stumps, called hip. Figures on the facing leaf at far left not counted.'),
('Cs161','no ankle or foot is visible on this page','clear','Every body ends at the thighs or higher in the green field or at the outline.'),
('Cs411','no figure sits on a seat, stool or bench','clear','All 13 are in the two green enclosures; no seat drawn.'),
('Cs326','writing only to its left: it ends its line','clear','Bare parchment to the right of the box; writing to the left.'),
('Cs274','A','clear','A stands in the first line of writing, B about halfway down.')]
with open('readers/counts/b-c17.tsv','w') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write('\t'.join(r)+'\n')
