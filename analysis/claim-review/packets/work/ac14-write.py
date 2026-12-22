S="; "
a62=S.join([
"HEADS (group+number, tile place, a level, b cut by, c hands, d object, e sex, flag)",
"A1 r1c2 6.5 1.5, a not cut off, b nothing (tub in front is drawn see-through, legs and feet show), c both hands free, raised together, dots start at the fingertips, d none, e chest or groin shown and none of these drawn, clear",
"B1 r1c1 3.5 6.0, a not cut off, b nothing, c left-hand one free, right-hand one holding a loose object (stalk with three heads), d nearer end points away from the body, at own groin no, e breasts drawn, clear",
"C1 r2c1 4.0 2.0, a ankle, b a drawn rim or wall in front of the body (toes end at the rim, blue round the feet), c left-hand one free, raised, right-hand one holding a loose object (hanging red and white thing), d nearer end points away from the body, at own groin no, e breasts drawn, doubtful for a and b, rest clear",
"D1 r2c1 4.5 5.5, a not cut off, b nothing, c left-hand one free, right-hand one on the rim or outer edge of the scalloped field, d none, e breasts drawn, clear",
"E1 r3c1 5.0 2.5 (body slants head down), a hip, b a drawn rim or wall in front of the body (lower edge of the wide tube), c one arm goes up behind the tube edge, hand hidden, other hand on the outer edge of the scalloped field, d none, e breasts drawn, doubtful for a and the hands, rest clear",
"GROUPS",
"A heads 1-1, not cut off 1, hands on or in something 0, none of these drawn 1, clear",
"B heads 1-1, not cut off 1, hands on or in something 0 (1 holds a loose object), breasts 1, clear",
"C heads 1-1, ankle 1, hands on or in something 0 (1 holds a loose object), breasts 1, clear",
"D heads 1-1, not cut off 1, hands on or in something 1, breasts 1, clear",
"E heads 1-1, hip 1, hands on or in something 1 (1 more hidden), breasts 1, clear",
"PAGE total 5-5, clear"])
a373=S.join([
"HEADS (group+number, tile place, a level, b cut by, c hands, d object, e sex, flag)",
"A1 r1c1 2.5 2.5, a hip (just below the groin), b a drawn rim or wall in front of the body, c left-hand one free, hanging, right-hand one inside a tube mouth, d none, e breasts drawn, clear",
"B1 r1c2 7.0 3.5, a knee, b a drawn rim or wall in front of the body, c upper hand inside a tube mouth, lower hand at the falling lines, fingertips in their edge, d none, e chest or groin shown and none of these drawn, doubtful for a and the lower hand, rest clear",
"C1 r2c1 2.5 3.5, a knee, b a drawn rim or wall in front of the body, c both hands on the rim of a tube mouth, one on the upper and one on the lower tube, d none, e breasts drawn, doubtful for a, rest clear",
"D1 r2c1 2.5 7.5, a hip, b a drawn rim or wall in front of the body, c left-hand one free, hanging outside the tub, right-hand one inside the blue mouth of a vessel, d none, e breasts drawn (small faint curve and a bump in the outline), doubtful for e, rest clear",
"GROUPS",
"A heads 1-1, hip 1, hands on or in something 1, breasts 1, clear",
"B heads 1-1, knee 1, hands on or in something 2, none of these drawn 1, doubtful",
"C heads 1-1, knee 1, hands on or in something 2, breasts 1, doubtful",
"D heads 1-1, hip 1, hands on or in something 1, breasts 1, doubtful",
"PAGE total 4-4, clear"])
R=[("Cs062",a62,"clear","Two counts agree. Each figure has its own tub or field or stands alone. Parts of figures on the facing page at the right edge are left out."),
("Cs209","none of these, with at least one ankle or foot visible","clear","Feet visible at A1, B1, D1, ankles at C1. No wound, blade or stream starting at the skin. C1 stands in blue; D1's feet are on scalloped lines."),
("Cs097","no figure sits on a seat, stool or bench","clear","A1 and C1 stand in tubs, B1 stands free, D1 stands with one knee raised in a scalloped pool, E1 hangs from a tube."),
("Cs066","writing only to its right: it begins its line","clear","Left of the box is only the margin with the hanging red object; writing goes on to the right."),
("Cs281","A","clear","A is in the first line of writing, B about halfway down the page."),
("Cs373",a373,"clear","Two counts agree. Left out: a faint head on the leaf behind, above the top edge (r1c2 6.5 1.0)."),
("Cs110","no ankle or foot is visible on this page","clear","All four bodies go into a tub or tube mouth above the ankle. The streams leave the tubs, not a foot."),
("Cs081","no figure sits on a seat, stool or bench","clear","All four are in wide mouths of tubs or tubes. C1 looks half seated, but in the tub mouth."),
("Cs481","writing only to its left: it ends its line","clear","Right of the box come only bare page and the falling lines of the drawing."),
("Cs434","A","clear","A is just under the arch at the top, B near the middle of the page.")]
open('readers/counts/a-c14.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in R))
for r in R: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
