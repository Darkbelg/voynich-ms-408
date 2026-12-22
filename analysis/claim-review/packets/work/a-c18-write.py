S="surface of a coloured field"; R="drawn rim or wall in front"
br="breasts drawn"
own="free, own body or hidden"
def row(id,place,flags,lev,cut,h1,h2,obj,sex,sure):
    f=f" {flags}" if flags else ""
    return f"{id}: {place}{f}, (a) {lev}, (b) {cut}, (c) left hand {h1}, right hand {h2}, (d) {obj}, (e) {sex}, {sure}"
n="no loose object"
t148=[
row("A1","r3c1 8.5 0.5","part","knee",S,own+" (hangs free)",own+" (arm passes behind A2)",n,br,"doubtful for level"),
row("A2","r3c1 9.0 0.5","","knee",S,own+" (own lap)","on another figure (fingertips at thigh of A3, doubt)",n,br,"doubtful for hands and level"),
row("A3","r3c2 1.5 0.5","part","knee",S,own+" (arm passes behind A2)",own+" (raised fist, empty)",n,br,"doubtful for level"),
row("A4","r3c2 3.0 0.5","","knee",S,own+" (own thigh)",own+" (own hip)",n,br,"doubtful for level"),
row("A5","r3c2 4.0 0.5","","knee",S,own+" (points to own thigh)",own+" (own hip)",n,br,"doubtful for level"),
row("A6","r3c2 5.0 0.5","","knee",S,own+" (arm not visible)",own+" (own hip)",n,br,"doubtful for level"),
row("A7","r3c2 6.5 0.5","part","knee",S,"on another figure (side of A6)",own+" (own hip)",n,br,"doubtful for level"),
row("A8","r3c2 7.5 0.5","part","knee",S,"on another figure (side of A7)",own+" (own hip)",n,br,"doubtful for level"),
row("A9","r3c1 8.5 2.5","part","knee",S,own+" (hangs free)",own+" (arm not visible)",n,br,"doubtful for level"),
row("A10","r3c1 9.0 3.0","","knee",S,"on another figure (belly of A9)",own+" (own hip)",n,br,"doubtful for level"),
row("A11","r3c2 2.0 3.0","part","knee",S,"on another figure (side of A10)",own+" (own hip)",n,br,"doubtful for level"),
row("A12","r3c2 3.0 3.0","part","knee",S,"on another figure (back of A11)",own+" (own hip)",n,br,"doubtful for level"),
row("A13","r3c2 4.0 3.0","","knee",S,"on another figure (hip of A12, doubt)",own+" (own hip)",n,br,"doubtful for left hand and level"),
row("A14","r3c2 5.0 3.0","part","knee",S,"on another figure (back of A13)",own+" (raised, empty)",n,br,"doubtful for level"),
row("A15","r3c2 6.5 3.0","","knee",S,own+" (reaches towards A14, just short of it, doubt)","on another figure (lap of A16)",n,br,"doubtful for left hand and level"),
row("A16","r3c2 7.5 2.5","part","knee",S,own+" (hidden behind arm of A15)",own+" (arm runs down along the rim, hand not visible)",n,br,"doubtful for hands and level"),
"group A summary (one walled green field, upper row A1-A8, lower row A9-A16): heads 16-16; levels knee 16 (thighs folded, lower legs not shown, so hip is possible), all other levels 0; hands on or in something 7-10; breasts drawn 16, beard or male genitals 0, shown and none drawn 0, hidden 0; clear for heads and breasts, doubtful for levels and hands",
"page total low 16 high 16, clear",
"total 16-16"]
tube="inside a tube mouth"
t149=[
row("A1","r1c1 1.5 2.0","","knee",R,own+" (arm down the back, hand not visible)",tube,n,br,"clear"),
row("B1","r1c2 5.5 3.0","","hip",S,tube,own+" (hangs free)",n,br,"doubtful for level"),
row("C1","r1c1 1.5 6.5","","knee",S,own+" (hangs free)",tube,n,br,"clear"),
row("D1","r1c2 4.5 8.5","part","neck",S,own+" (not visible)",own+" (not visible)",n,"chest and groin both hidden or cut off","clear"),
row("E1","r3c1 2.0 3.5","","knee",R,"holding a loose object (long dotted spindle shape with a knobbed end)",own+" (stretched out, touches first mark of a label)","nearer end points away from the body, held at own groin no",br,"doubtful for direction of object"),
row("F1","r3c1 2.0 7.0","part","hip",R,own+" (own lap, close to pocket rim, doubt)","on another figure (belly of F2)",n,br,"doubtful for level and left hand"),
row("F2","r3c1 3.0 6.5","","knee",R,own+" (raised, empty)",own+" (hangs free)",n,br,"clear"),
row("F3","r3c1 5.0 7.0","part","chest",R,own+" (not visible)",own+" (not visible)",n,br+" (one small curve)","doubtful"),
row("F4","r3c1 6.0 3.5","part","knee",R,own+" (raised behind head)",own+" (raised, empty)",n,br,"doubtful for level, parchment damaged here"),
row("F5","r3c1 6.0 6.5","","hip",R,"holding a loose object (ring)","on the rim of its own pocket or own hip (doubt)","ring raised beside the head, nearer end points away from the body, held at own groin no",br,"doubtful for level, right hand and direction of object"),
row("F6","r3c1 8.5 7.0","part","chest",R,own+" (not visible)",own+" (not visible)",n,br+" (two faint small marks)","doubtful"),
row("F7","r3c1 8.5 3.5","part","hip",S,own+" (not visible)",own+" (hangs behind the back)",n,br,"doubtful for level"),
row("F8","r3c1 9.5 6.5","part","chest",R,own+" (not visible)",own+" (not visible)",n,br,"clear"),
row("F9","r3c2 3.0 6.5","part","chest",R,own+" (not visible)",own+" (not visible)",n,br+" (one wavy line)","doubtful"),
row("G1","r3c2 4.0 4.0","","knee",S,"inside a vessel (small tub beside it)",own+" (hangs free)",n,br,"doubtful for level"),
"group A summary: heads 1-1; knee 1; hands on or in something 1; breasts drawn 1; clear",
"group B summary: heads 1-1; hip 1; hands on or in something 1; breasts drawn 1; level doubtful",
"group C summary: heads 1-1; knee 1; hands on or in something 1; breasts drawn 1; clear",
"group D summary (lying in a funnel): heads 1-1; neck 1; hands on or in something 0; hidden or cut off 1; clear",
"group E summary (own tub against the green pool): heads 1-1; knee 1; hands on or in something 1; breasts drawn 1; clear",
"group F summary (green pool with its bays and pockets): heads 9-9; knee 2, hip 3, chest 4; hands on or in something 2-4; breasts drawn 9 of which 3 doubtful; heads clear, levels doubtful",
"group G summary (blue tub): heads 1-1; knee 1; hands on or in something 1; breasts drawn 1; level doubtful",
"all groups: beard or male genitals 0, shown and none drawn 0",
"page total low 15 high 15, clear",
"total 15-15"]
T="; "
nof="no ankle or foot is visible on this page || cut off or hidden (edge, fold, paint, stain, hole)"
nos="no figure sits on a seat, stool or bench"
rows=[
("Cs380",T.join(t148),"doubtful","Left and right are the viewer's. Heads clear in both directions. Not counted: half face, hair and limbs on leaves behind, and four figures on the facing page edge."),
("Cs472",nof,"doubtful","Legs end in the coloured field. Small lines at the knees of A14 could be taken for a foot. A foot at far left is on another leaf."),
("Cs236",nos,"clear","All sixteen sit or kneel directly in the green field; no furniture drawn. Under A16 one curved line with dashes, most likely her lap or a rim."),
("Cs310","writing only to its right: it begins its line","clear","Left of box A is empty margin; the line goes on to the right."),
("Cs286","A","clear","A is in the first line, B far lower in the second block."),
("Cs303",T.join(t149),"doubtful","Left and right are the viewer's. Eleven in the lower drawing and four above, same in both directions. Bays at the pool edge are counted with the pool."),
("Cs065",nof,"doubtful","All legs end at a rim or in the coloured field; the lowest, on E1 and G1, stop without a drawn ankle or foot."),
("Cs451",nos,"clear","Figures stand in tubs, tube mouths or the pool; D1 lies in a wide funnel. No furniture drawn."),
("Cs388","writing only to its left: it ends its line","clear","The run closes the line; to its right is only margin and the foot of the funnel drawing."),
("Cs404","A","clear","A is in the first line, B about halfway down the page."),
]
with open("readers/counts/a-c18.tsv","w") as f:
    f.write("n\tanswer\tsure\tnote\n")
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write("\t".join(r)+"\n")
