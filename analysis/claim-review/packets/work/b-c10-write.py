import csv
f="surface of the coloured field"
def h(id,place,lvl,cut,c,flag,e="breasts drawn",d="no loose object"):
    return f"{id} {place}: a {lvl}, b {cut}, c {c}, d {d}, e {e}, {flag}"
t=["Groups: A = upper green enclosure, B = lower green enclosure; numbered upper row first, then lower row, each from left to right",
h("A1","r2c2 1.5 1.5","knee",f,"one hand free, hanging in the field; the other hidden where its arm meets the arm of A2","clear"),
h("A2","r2c2 2.5 2.0","knee",f,"one hand free in the field; the other on its own hip","clear"),
h("A3","r2c2 3.5 2.0","knee",f,"one hidden where its arm meets the elbow of A2; the other on its own hip","clear"),
h("A4","r2c2 5.0 2.0","knee",f,"one hidden where its arm meets the hand of A3; the other on its own hip","clear"),
h("A5","r2c2 1.5 4.5, lying","knee",f+" and the hand of A6","one hidden where its arm meets the shoulder of A6; the other arm runs down to the inner edge of the rim, no hand drawn","doubtful for a and c"),
h("A6","r2c2 2.0 4.0, lying","knee",f,"one hidden where its arm meets the back of the head of A7; the other on its own hip, beside the leg end of A5","doubtful for the second hand"),
h("A7","r2c2 3.5 4.0, lying","knee",f,"one free, raised in the field; the other hidden behind A6, or it is the small pale shape under the thigh of A6","doubtful for the second hand"),
h("B1","r3c2 1.0 3.5","knee",f,"one free, hanging in the field; the other on its own hip","clear"),
h("B2","r3c2 2.5 3.5","knee",f,"one hidden where its arm meets the arm of B1; the other arm hangs free and ends in a point, no fingers","clear"),
h("B3","r3c2 3.5 3.5","knee",f,"one hidden where its arm meets the elbow of B2; the other hidden behind its own hip","clear"),
h("B4","r3c2 5.0 4.5, part (lower body behind B8)","hip","another figure (B8)","one hidden behind the hair of B8; the other hidden at its own hip near the hand of B8","clear"),
h("B5","r3c2 0.5 5.5","knee",f,"one on a small yellow scaled heap at the inner edge of the enclosure, counted as rim; the other hidden behind its own hip","doubtful for rim"),
h("B6","r3c2 1.5 5.5","knee",f,"one hidden, a short arm end beside B5; the other on its own hip","clear"),
h("B7","r3c2 2.5 5.5","knee",f,"one hidden where its arm meets the wrist of B6; the other on its own hip","clear"),
h("B8","r3c2 4.5 5.5","knee",f,"one hidden where its arm meets the wrist of B7; the other on another figure, the hip of B4","clear"),
"Group A: heads 7-7; knee 7; hands on or in something 0-7 (high if arm ends that meet a neighbour or the rim are counted); breasts 7, beard or male genitals 0, none drawn 0, hidden 0; clear for heads",
"Group B: heads 8-8; knee 7, hip 1; hands on or in something 2-7 (B5 on the heap, B8 on B4; high as in A); breasts 8, beard or male genitals 0, none drawn 0, hidden 0; clear for heads",
"Page: total 15-15"]
s=lambda n,cl,face,run,fl:f"{n}) {cl}: {face}; {run}; {fl}".replace("; ",", ")
sec=["Runs are given as: in the field / at the inner end below the face, on the centre side of the inner circle. Every face is uncoloured with a coloured crescent beside it, the colour is that of the crescent",
s(1,"1","face, yellow","runs 0 / 1","clear"),
s(2,"2","face, red","runs 2 / 1","clear"),
s(3,"2:30","face, yellow","runs 1 / 1","clear"),
s(4,"3:30","face, yellow, larger","runs 0-2 (a third row of two runs stands a little apart from the block) / 1","doubtful for runs"),
s(5,"5","face, red","runs 1 / 1","clear"),
s(6,"6","face, red","runs 0 / 1","clear"),
s(7,"7","face, yellow","runs 0 / 1","clear"),
s(8,"8","two faces, one yellow at 8:30 and one red at 8 or just below","runs 1-2 / 2, two blocks of lines, no line seen between the two halves","doubtful whether one sector or two"),
s(9,"9:30","face, red","runs 1 / 1","clear"),
s(10,"10:30","face, yellow","runs 0 / 1","clear"),
s(11,"11:30","face, red","runs 1 / 1","clear"),
"total 11-12"]
rows=[
("Cs143","; ".join(t),"clear","Both counts give 7 and 8. Left out: figures on the facing page at the left edge and a head on a leaf behind, r1c2 6.5 1.0."),
("Cs070","no ankle or foot is visible on this page","doubtful","Legs end near the knee in green. One small pale shape under the thigh of A6 could be a foot or a hand; no cut, blade or drops there."),
("Cs320","no figure sits on a seat, stool or bench","clear","All 15 figures stand, crouch or lie in the two green fields; no seat is drawn."),
("Cs061","no such outline","clear","Only fans, tubes, streams and two enclosures; no larger body line around or behind them."),
("Cs235","some parts match","doubtful","A scaled fan with a stream at each top corner; but four tubes left against one right, and both enclosures lie right of the middle, one above the other."),
("Cs184","as a built wall: masonry, planks, hoops or a moulded edge","doubtful","Upper: double line filled with groups of strokes and dots, hatched band inside. Lower: thin line or lines with hatched band. No masonry or planks; nearest is moulded edge."),
("Cs044","writing on both sides of it in the same line","clear","Box stands mid-line; it touches two lines and both continue left and right."),
("Cs389","B","clear","B is at the first line of the text, A about halfway down the upper block."),
("Cs523","writing only to its right: it begins its line","clear","Box is at the left margin of the text block; the line runs on to the right."),
("Cs216","; ".join(sec),"doubtful","Eleven dividing lines found both ways round. The wide field at 8 has two faces and two blocks, but no line between them even with contrast raised."),
("Cs096","inside the box","clear","A is near the middle of box B."),
]
with open('readers/counts/b-c10.tsv','w') as o:
    o.write("n\tanswer\tsure\tnote\n")
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        o.write("\t".join(r)+"\n")
