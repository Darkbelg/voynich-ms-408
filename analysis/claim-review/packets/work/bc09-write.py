B="breasts drawn"
heads=[
"A1 | r1c1 4.5 2.0 | (a) knee | (b) a drawn rim or wall in front of the body | (c) hand at left: free; hand at right: inside a tube mouth | (d) no loose object | (e) breasts drawn, small | clear",
"A2 | r1c2 1.0 1.5 | (a) knee | (b) the surface of a coloured field the body stands in (blue) | (c) hand at left: inside a tube mouth; hand at right: inside a tube mouth | (d) no loose object | (e) breasts drawn | clear",
"A3 | r1c2 8.0 1.5 | (a) knee | (b) a drawn rim or wall in front of the body (scalloped edge) | (c) hand at left: inside a tube mouth; hand at right: on the rim or outer edge of its own enclosure | (d) no loose object | (e) breasts drawn | clear",
"B1 | r2c1 4.5 2.0 | (a) knee | (b) a drawn rim or wall in front of the body | (c) hand at left: free; hand at right: inside a tube mouth | (d) no loose object | (e) breasts drawn, one contour | clear",
"C1 | r2c2 8.5 2.5 | (a) knee | (b) a drawn rim or wall in front of the body | (c) hand at left: inside a tube mouth; hand at right: hidden, the arm runs into the page fold | (d) no loose object | (e) breasts drawn, small | clear",
"D1 | r2c1 5.0 7.5 | (a) knee | (b) a drawn rim or wall in front of the body | (c) three hands drawn: two at left free; one at right inside a tube mouth | (d) no loose object | (e) breasts drawn | clear",
"E1 | r3c2 8.5 2.0 | (a) ankle, doubt: feet may be hinted | (b) a drawn rim or wall in front of the body | (c) hand at left: inside a tube mouth; hand at right: on the rim or outer edge of its own vessel, doubt | (d) no loose object | (e) breasts drawn, small | doubtful",
]
groups=[
"Group A (three pools inside one joined outline): heads 3-3; knee 3; hands on or in something 5; breasts drawn 3 | clear",
"Group B: heads 1-1; knee 1; hands on or in something 1; breasts drawn 1 | clear",
"Group C: heads 1-1; knee 1; hands on or in something 1; breasts drawn 1 | clear",
"Group D: heads 1-1; knee 1; hands on or in something 1; breasts drawn 1 | clear",
"Group E: heads 1-1; ankle 1; hands on or in something 1-2; breasts drawn 1 | doubtful",
]
def q(s): return s.replace('; ',', ')
r1="; ".join(q(h) for h in heads)+"; "+"; ".join(q(g) for g in groups)+"; total 7-7"
R=[
("Cs394",r1,"clear","Seven heads both ways round. D1 has three forearms with hands. Arms and hair on the leaf edges at far left belong to other leaves and are not counted."),
("Cs511","none of these, with at least one ankle or foot visible","doubtful","Only E1: the leg flares at its lower end just inside the rim, perhaps a foot; nothing drawn at it. All other legs end higher."),
("Cs129","no figure sits on a seat, stool or bench || drawn but unclear","doubtful","All seven stand in wide mouths. Behind A2's hips a faint box-like frame with uprights, like a stool or chair, goes down to the pool; no hole or cloth drawn."),
("Cs142","uneven, swelling and narrowing along their length","clear","Bent, folded or flaring tubes, widths change, no rings at regular steps. Only the foot under D1's vessel has rings, and that is a stand."),
("Cs282","no such outline","clear","Tubes, pools and swellings lie on bare page; no enclosing trunk or limb."),
("Cs266","without any such order","clear","Three pointed drops hang in a row under the top middle pool; folded tube at right, vessels at both margins, none matched left and right."),
("Cs450","writing only to its right: it begins its line","clear","Box A is at the left edge of the text block, bare page to its left."),
("Cs265","B","clear","B stands in the first line of the text block, A far lower at right."),
("Cs327","writing only to its left: it ends its line","clear","Box A is at the right end of the line; bare page to its right."),
("Cs082","in a pointed roof or spire","clear","Each bulge carries a tapering top with a small round swelling and a thin point; six such points seen."),
("Cs140","a narrow neck below the top / a separate foot or stand","doubtful","Front three: ribbed bulge, collar, tapering neck to knob and point; below, a stem with ring and spreading scalloped foot. No windows, door or masonry."),
("Cs353","wholly inside box B","clear","All four corners of A lie within B's corners."),
]
with open('readers/counts/b-c09.tsv','w') as f:
    f.write("n\tanswer\tsure\tnote\n")
    for r in R:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write("\t".join(r)+"\n")
