R="a row of pen strokes of differing shapes, like the lines of writing on this page"
rows=[
("P1130","1. lower body, just below its upper trim; total 1-1; no such part","clear","One row in a gap left in the red, tall strokes rising above. Below it one lone faint mark, no row. Larger of two drums called lower body."),
("P1177","the same leaf, with no edge between","clear","Parchment runs unbroken around the box; no edge, hole or shadow; the ink sits in line with its neighbours."),
("P1042","inside the object with rim A","clear","Ink lies on the red band between the trims of the upper object, whose foot ends well above rim B."),
("P1089",R,"clear","Row of differing pen strokes over or under the green wash in the top oval."),
("P1136","cannot tell","doubtful","No paired view with a box H is supplied with this question; only the picture with boxes A to E."),
("P1001","1. lower body, upper third of the red field; total 1-1; no such part","clear","One row shows through the red. Upper drum has only red lines and columns of dashes. Two drums, so the larger is called lower body."),
("P1048","another surface, visible beyond an edge of that leaf","clear","The upper edge of the leaf with B runs just under box A and cuts off the drawing there."),
("P1095",R,"clear","Dark strokes of differing shapes show through the red paint."),
("P1142","an evenly repeating motif (equal dots, teeth or short strokes), like trim along a band","clear","Five similar small rings spaced evenly along a curved collar."),
("P1007","none found: low 0, high 0; no such part","doubtful","Only dots, teeth and scallops. Red middle body is dense, but no strokes appear even with contrast raised; a very faint row could be missed."),
("P1054","1. lower body, upper half of the red field; total 1-1; top oval","clear","One row shows through the red. The opaque dark blue in the top oval would hide ink. Dark spots at the foot of the upper drum look like trim."),
("P1101",R,"doubtful","Worn and under green paint, with a small hole at the left, but separate dark strokes of differing shapes remain in a line."),
("P1148","the upright through point D","clear","The blade hangs from a forked, arched stalk that runs right and joins the upright at D."),
("P1013","at the right-hand edge or fold of the leaf, cut off there or running over it","clear","Stalk widens into a green blade that narrows, curls up at lower right and is cut by the fold."),
("P1060","yes, both are parts of one continuous outline","clear","Stepped underside of the Q drum runs into a blue neck that stands on the collar of the P drum; no gap."),
("P1107","between the top rim and the foot of A","clear","Box K is level with the lower red band and wide collar of A, well above its foot."),
]
with open("readers/place/a-place1-06.tsv","w") as f:
    f.write("n\tanswer\tsure\tnote\n")
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write("\t".join(r)+"\n")
