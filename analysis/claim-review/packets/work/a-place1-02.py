R=[
("P1034","none found: low 0, high 0; no such part; total 0-0","clear","Only repeated strokes, teeth, arches and ringed windows along bands. Red and green fields are plain; opaque red, but not dark."),
("P1081","outside every drawn outline","clear","Word in a line of writing on open parchment; only a pale green stain without outline lies behind it."),
("P1128","none found: low 0, high 0; hidden: upper body (dark blue band), and a small scorched spot at the lower left corner of the lower body; total 0-0","doubtful","Only teeth and rows of equal dots. Blue band is very dark; red band is opaque but shows only scratches and a hole."),
("P1175","no, parchment or writing lies between","clear","Bare parchment separates its bulb and left arms from the foot of B; no line crosses the gap."),
("P1040","1. foot (inside the base oval): one very faint row of short strokes, with a hooked stroke and two small curved marks toward the right; may be only trim; low 0, high 1; hidden: the opaque blue bands of the upper body, middle body, lower body and the stem; total 0-1","doubtful","Foot marks are mostly equal short strokes, very pale; only the hook and two curves at right differ. Elsewhere scallops and teeth."),
("P1087","a row of pen strokes of differing shapes, like the lines of writing on this page","clear","One group within a continuous line of writing on bare parchment."),
("P1134","none found: low 0, high 0; no such part; total 0-0","clear","Only teeth, dots, loops, arches and curved strokes repeated along bands. Red is opaque in places but not dark."),
("P1181","on another surface, visible beyond the left edge of the main leaf","clear","The dark gutter line and leaf edge run between the green shape and the main leaf."),
("P1046","1. faded red, 4-17%, narrow upright streaked shape, no hook; 2. brown, 23-33%, bundle of hanging strands, one ending in a small hook at 29% with open side up; 3. blue (stem) with brown and blue cap and legs, 42-61%, thin upright stem, its top curl at 42-44% open down, cap at 48-51%, its foot at 60-61% a small curl open up; 4. green, 69-90%, large rounded body narrowing down into a hook at 81-90% with open side up; 5. brown strokes with a faint green tint, 93-97%, nearly level streaks rising to the right, no hook; total 3-6","doubtful","All lie beyond the gutter line on the neighbouring surface. Items 2 and 5 are mostly pen line with little paint; item 3 could count as two."),
("P1093","among the lines of that block","clear","Its two side lines end open level with the second-lowest line, in a gap left in the lowest two lines; unbroken lines pass above."),
("P1140","above the top rim of A","clear","K lies in a line of writing well above the rim of the object; about 190 view pixels higher."),
("P1005","cannot tell","doubtful","The paired view is not supplied or named in this question, so its box A cannot be compared. Here only C holds drawing beside the left gutter."),
("P1052","another surface, visible beyond an edge of that leaf","clear","The leaf edge and gutter shadow run from top to bottom between the writing and K."),
("P1099","no, parchment or writing lies between it and both","clear","A narrow strip of bare parchment separates it from the left drawing's arm; only a crease, not a drawn line, crosses it."),
("P1146","none found: low 0, high 0; no such part; total 0-0","clear","Only a ring of short strokes, a scalloped band and coloured stripes; one plain ring on the foot."),
("P1011","writing at both ends, in one continuous block of lines","clear","Both tops reach the lowest two lines of the same block, whose lines run across from E to D."),
]
for r in R: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
open("readers/place/a-place1-02.tsv","w").write("n\tanswer\tsure\tnote\n"+"".join("\t".join(r)+"\n" for r in R))
