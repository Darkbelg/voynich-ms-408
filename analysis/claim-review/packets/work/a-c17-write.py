KN,HI,WA='knee','hip','waist'
FI='the surface of a coloured field the body stands in';RIM='a drawn rim or wall in front of the body';OT='another figure'
own='free, on its own body, or hidden';oth='on another figure';rim='on the rim or outer edge of a vessel, tube mouth or enclosure';obj='holding a loose object'
br='breasts drawn'
def L(i,p,a,b,h1,h2,d,f,e=br): return f"{i}: {p}, (a) {a}, (b) {b}, (c) left hand in picture {h1}, right hand in picture {h2}, (d) {d}, (e) {e}, {f}"
no='no loose object'
r146=[
L('A1','r1c1 5.0 1.5',KN,FI,rim+' (doubt: or on own hip)',obj+' (long spindle shape with a row of short strokes)','nearer end away from the body, at own groin no','doubtful'),
L('B1','r1c2 8.5 1.5',KN,FI,rim,own,no,'doubtful'),
L('C1','r2c1 5.0 2.0',KN,RIM,own,obj+' (small round red thing)','nearer end away from the body, at own groin no','doubtful'),
L('D1','r2c2 8.5 2.0',KN,FI,obj+' (stalk with small rings, its foot on the tub rim)',own,'nearer end away from the body, at own groin no','doubtful'),
L('E1','r2c1 4.5 7.0',HI+' (cut at mid thigh)',RIM,rim,rim,no,'clear'),
L('F1','r2c2 8.5 7.5 part',KN,OT,oth+' (head of F2)',own,no,'clear'),
L('F2','r2c2 7.5 8.5','not cut off, the whole body is drawn','nothing',rim+' (doubt: inside its own cup at the front rim)',oth+' (doubt: raised arm ends at the hip of F1, hand not drawn)',no,'doubtful'),
L('G1','r3c1 4.0 7.5 lying','not cut off, the whole body is drawn','nothing',own,own+' (hands not clearly drawn)',no,'doubtful'),
L('G2','r3c1 4.5 6.0 part',KN,OT,own,own+' (hands not drawn)',no,'doubtful'),
L('G3','r3c1 5.0 6.0 part',KN,OT,own+' (not drawn)',own,no,'doubtful'),
L('G4','r3c2 1.5 7.0',KN,RIM+' (legs end on the lower outline of the pool)',own,own,no,'doubtful'),
L('G5','r3c2 8.0 7.0',KN,FI,own,own+' (both arms stretched to the right)',no,'clear'),
'Group A: heads 1-1, knee 1, hands on or in something 1-2, breasts drawn 1','Group B: heads 1-1, knee 1, hands 1, breasts drawn 1','Group C: heads 1-1, knee 1, hands 1, breasts drawn 1','Group D: heads 1-1, knee 1, hands 1, breasts drawn 1','Group E: heads 1-1, hip 1, hands 2, breasts drawn 1','Group F: heads 2-2, knee 1, not cut off 1, hands 2-3, breasts drawn 2','Group G: heads 5-5, knee 4, not cut off 1, hands 0, breasts drawn 5',
'Page: all other classes of (e) 0','total 12-12']
r147=[
L('A1','r1c1 4.0 2.5',HI,FI,rim,own,no,'clear'),
L('A2','r1c1 5.0 2.5',HI,FI,oth+' (A1)',oth+' (chest of A3)',no,'clear'),
L('A3','r1c1 6.5 2.5',HI,FI,oth+' (A2)',own,no,'clear'),
L('A4','r1c1 8.0 2.5',HI,FI,oth+' (A3)',own,no,'clear'),
L('A5','r1c2 1.5 2.5',HI,FI,oth+' (A4)',own,no,'clear'),
L('A6','r1c2 2.5 2.5',HI,FI,oth+' (A5)',own,no,'clear'),
L('A7','r1c2 4.0 2.5',HI,FI,oth+' (A6)',rim+' (doubt: or on own hip)',no,'doubtful'),
L('B1','r3c1 4.0 3.5',HI,FI,rim+' (doubt: arm ends at the left edge)',own,no,'doubtful'),
L('B2','r3c1 5.5 3.5',HI,FI,oth+' (B1)',own,no,'clear'),
L('B3','r3c1 7.0 3.5',HI,FI,oth+' (wrist of B2)',own,no,'clear'),
L('B4','r3c1 8.5 3.5',HI,FI,oth+' (B3)',oth+' (doubt: fingertips at the forearm of B5)',no,'doubtful'),
L('B5','r3c2 2.0 3.5',HI,FI,own,own+' (doubt: crosses the arm of B6)',no,'doubtful'),
L('B6','r3c2 3.0 3.5 part',WA,RIM,oth+' (back of B5)',own+' (not drawn)',no,'doubtful'),
'Group A: heads 7-7, hip 7, hands on or in something 7-8, breasts drawn 7','Group B: heads 6-6, hip 5, waist 1, hands on or in something 4-7, breasts drawn 6',
'Page: all other classes of (e) 0','total 13-13']
# hands in A: A1 1, A2 2, A3-A6 1 each, A7 1-2 = 8-9
r147[13]=r147[13].replace('7-8','8-9')
rows=[
('Cs123','; '.join(r146),'doubtful','Heads clear, two counts agree. Leg levels and faint hands doubtful. Not counted: scaly animal r1c1 4.5 8.0; headless body parts on other leaves at the left edge.'),
('Cs296','none of these, with at least one ankle or foot visible','doubtful','F2 shows two feet, G1 probably two. The scaly blue band runs past the feet of F2 and is already there above them.'),
('Cs324','no figure sits on a seat, stool or bench','clear','F2 sits in the wide mouth of a cup and is left out; all others stand in tubs, cloud-like rims or the pool.'),
('Cs108','writing only to its right: it begins its line','clear','Box A is the first run at the left margin; the line continues to the right.'),
('Cs347','A','clear','A lies in the first line of writing, B about halfway down the page.'),
('Cs208','; '.join(r147),'doubtful','Heads clear, two counts agree. Hip means cut at upper or mid thigh. Some hands doubtful. Figures at the left edge belong to the facing page.'),
('Cs161','no ankle or foot is visible on this page','clear','All thirteen bodies end at the thigh or waist in the green field or behind the rim.'),
('Cs411','no figure sits on a seat, stool or bench','clear','All figures are in the two green pools; no seat is drawn.'),
('Cs326','writing only to its left: it ends its line','clear','Bare parchment to the right of box A; several runs to its left.'),
('Cs274','A','clear','A lies in the first line of writing, B far lower.'),
]
import os
os.makedirs('readers/counts',exist_ok=True)
with open('readers/counts/a-c17.tsv','x') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write('\t'.join(r)+'\n')
