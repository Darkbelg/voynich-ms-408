R=[]
A=lambda *r:R.append(r)
heads=[
"A1 r2c2 1.25 1.7 | (a) knee (b) coloured field (c) left hand free; right hand hidden, arm ends on the arm of A2 (e) breasts drawn | clear",
"A2 r2c2 2.35 1.75 | (a) knee (b) coloured field (c) left hand free in the field near the hip of A1; right hand on its own hip (e) breasts drawn | clear",
"A3 r2c2 3.4 1.75 | (a) knee (b) coloured field (c) left hand hidden, arm ends on the elbow of A2; right hand on its own hip beside the wrist of A4 (e) breasts drawn | clear",
"A4 r2c2 5.15 2.25 | (a) knee (b) coloured field (c) left hand hidden, arm ends on the hand and hip of A3; right hand on its own hip (e) breasts drawn | clear",
"A5 r2c2 1.2 4.25, lying, part | (a) knee (b) another figure, the hand and thigh of A6 (c) one arm ends on the shoulder of A6, its hand hidden; other hand hidden (e) breasts drawn | doubtful",
"A6 r2c2 2.0 3.95, lying | (a) knee (b) coloured field (c) one arm ends on the hair of A7, its hand hidden; other hand on its own thigh where it meets the legs of A5 (e) breasts drawn | doubtful",
"A7 r2c2 3.3 3.8, lying | (a) knee (b) coloured field (c) one hand free, raised; other arm lies over the hip of A6, its hand not clear (e) breasts drawn | doubtful",
"B1 r3c2 1.25 3.35 | (a) knee (b) coloured field (c) left hand free, hanging in the field; right hand on its own hip (e) breasts drawn | clear",
"B2 r3c2 2.45 3.4 | (a) knee (b) coloured field (c) left hand hidden, arm ends on the arm of B1; right hand not clear, free or hidden (e) breasts drawn | clear",
"B3 r3c2 3.6 3.35 | (a) knee (b) coloured field (c) left hand hidden, arm ends on the elbow of B2; right hand on its own hip or hidden behind it (e) breasts drawn | clear",
"B4 r3c2 5.1 4.8, part | (a) hip (b) another figure, B8 (c) left hand hidden behind the head of B8; right hand hidden under the hand of B8 (e) breasts drawn | doubtful",
"B5 r3c2 0.7 5.45 | (a) knee (b) coloured field (c) left hand on the scaled yellow piece at the rim; right hand hidden or not drawn, arm ends between its hip and B6 (e) breasts drawn | clear",
"B6 r3c2 1.65 5.65 | (a) knee (b) coloured field (c) left arm a short stub, hand hidden; right hand on its own hip (e) breasts drawn | clear",
"B7 r3c2 2.65 5.65 | (a) knee (b) coloured field (c) left hand hidden, arm ends on the forearm of B6; right hand on its own hip (e) breasts drawn | clear",
"B8 r3c2 4.45 5.45 | (a) knee (b) coloured field (c) left arm ends on the wrist of B7; right hand on the wrist and hip of B4 (e) breasts drawn | clear"]
A('Cs143',"; ".join(heads)+"; (d) no loose object in any hand, for all heads; left and right mean the viewer's side; numbering: back row from the left, then front row from the left (B4 is behind B8); GROUP A, upper green pool: heads 7-7; knee 7, all others 0; hands on or in something 5-6; breasts drawn 7, other classes 0 | clear; GROUP B, lower green pool: heads 8-8; knee 7, hip 1; hands on or in something 6-7; breasts drawn 8, other classes 0 | clear; page total 15-15; total 15-15",'clear',"Counted both ways: 7 and 8. Arms ending on a neighbour counted as hands on something though fingers are seldom drawn. Slivers of other leaves at the edges left out.")
A('Cs070','no ankle or foot is visible on this page','doubtful',"Legs end in the green field at or just below the knee. A pale pointed piece under the thigh of A6 could be a foot; nothing at it.")
A('Cs320','no figure sits on a seat, stool or bench','clear',"All stand, bend or lie in the two green pools; no seat drawn.")
A('Cs061','no such outline','clear',"Tubes, streams and two pools stand on bare parchment beside the writing.")
A('Cs235','some parts match','doubtful',"Only the two scaled fans in the top corners mirror each other. Four tubes left of the join, one right; both pools lie right of the middle.")
A('Cs184','as a built wall: masonry, planks, hoops or a moulded edge','doubtful',"Upper pool: double line banded with groups of short strokes and dots, hatching inside. Lower pool: plain double line with hatching. Neither is wavy.")
A('Cs044','writing on both sides of it in the same line','clear',"Ink runs stand left and right of the box at the same height.")
A('Cs389','B','clear',"B is at the first line of writing, A far lower beside the upper pool.")
A('Cs523','writing only to its right: it begins its line','clear',"Bare margin to the left, the line goes on to the right.")
s=[("1:00 (middle about 12:45)","one face, yellow crescent","0 above the face, 1 below","clear"),
("2:00","one face, red crescent","2 above the face, side by side, 1 below","clear"),
("2:30","one face, yellow crescent","1 above the face, 1 below","clear"),
("3:30","one face, yellow crescent","2 above the face, side by side, 1 below","clear"),
("5:00","one face, red crescent","1 above the face, 1 below","clear"),
("6:00","one face, red crescent","0 above the face, 1 below","clear"),
("7:00","one face, yellow crescent","0 above the face, 1 below","clear"),
("8:00, wide field from about 7:20 to 9:00","two faces, red crescent at 7:45 and yellow crescent at 8:40","1 above the red face, 0 above the yellow face, 1 below each","doubtful, no line seen between the two faces"),
("9:30","one face, red crescent","1 above the face, 1 below","clear"),
("10:30","one face, yellow crescent","0 above the face, 1 below","clear"),
("11:30","one face, red crescent","1 above the face, 1 below","clear")]
A('Cs216',"; ".join(f"{i}. {c}: {f}; runs alone: {r} | {q}" for i,(c,f,r,q) in enumerate(s,1))+"; above = between the block and the face, below = at the inner end next to the face; low total 11, high total 12; total 11-12",'doubtful',"Eleven dividing lines both ways round. The field at 8:00 holds two faces and two blocks without a line between; 12 if divided. Faces themselves bare, crescent coloured.")
A('Cs096','inside the box','clear',"The point lies well within the four corner marks.")
for r in R: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
open('readers/counts/a-c10.tsv','w').write("n\tanswer\tsure\tnote\n"+"".join("\t".join(r)+"\n" for r in R))
