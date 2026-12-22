from pathlib import Path
A=Path(__file__).resolve().parents[2]
H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
R=[]
def r(*c):
    assert len(c)==13,(c[0],len(c)); R.append(c)
r('L110','Still plausible','The blades on scan 179 and the tips on scan 180 lean toward the same hidden place in the fold, so nothing excludes one plant. The join itself cannot be seen, and that was fixed beforehand as the ceiling.','medium',
'If true: two halves of one fan, both coming together in the fold at one height. If the tips were a different plant, they would come together at another height or away from the fold.',
'Both readers (doubtful): on scan 179 the blades come together beside the fold, at about 95 % of the box. On scan 180 both see five to seven overlapping tips with the broad ends toward the fold. After alignment the two meeting heights differ by about 30 px for reader a and about 150 px for reader b (the limit was 100). I see the same: left half leaning down right, right half leaning down left, similar narrow overlapping blades, green paint on both sides and in the folded strip.',
'For reader b the heights do not agree, and the blades on scan 180 are nearly parallel, so their meeting place is a rough guess. A second hidden stem would look the same.',
'A photograph of the opened fold that shows one stem or two would settle it.','The ink inside the fold of f101v between the two photographs.',
'On both sides of the fold there is a half fan of narrow overlapping blades that leans toward the fold at about the same height.',
'The tips on scan 180 are not only pale: at least two are painted green, like the blades on scan 179.','new',
'scan 179 box 2089,1288,2363,1789 (f. 101v, F185) ; scan 180 box 468,1530,581,1790 (f. 101v, tips at the fold)')
r('L111','Insufficient evidence','Hidden: the root on scan 180 is clear, but on scan 179 there is only a dark worn patch without a readable outline. It cannot be shown to be a root.','medium',
'If true: a dark spreading root on scan 179 that runs into the fold unclosed, at the height of the one on scan 180. If they were separate drawings: two different outlines, or a closed end on one side.',
'Scan 180: both readers (doubtful) see one dark spreading root at 35 to 49 % that runs into the fold without closing. Scan 179: both say that no root meets the fold; reader b mentions a dark worn patch in the strip beyond the fold. I see that patch as purple-black at y 566 to 754, which the alignment turns into about y 670 to 865 on scan 180. The body of the root there lies at about y 700 to 875. The colour also agrees. No arms or rootlets can be seen in the patch.',
'The patch agrees in height and colour with the root, better than chance would suggest. It may even be the same ink seen in both photographs.',
'A readable outline in the strip on scan 179 or an opened fold would raise it to a real join or show two drawings.','A flat photograph of the fold strip, with the left half of the root.',
'A dark purple patch in the fold strip of scan 179 lies at the same height as the dark root at the fold on scan 180.',
'The record speaks of a dark spreading root at the right fold of scan 179. Only a dark patch without outline is visible there; the spreading root is seen on scan 180 alone.','new',
'scan 179 box 2466,560,2595,760 (f. 101v, dark patch in the strip) ; scan 180 box 380,600,660,1000 (f. 101v, dark root at the fold)')
r('L112','Still plausible','The leaf of F007 ends inside the upper rim and nothing separates them, but a small holder with a leaf tip in it would be drawn the same way. The two readers differ on whether the lower end goes on as a plant part, so the fixed rule for plant parts is not met.','medium',
'If true: lines that run on from leaf to collars and on into rootlets, tendrils or a cut end. If it were a small holder: a closed bottom, a foot or a stand, and a gap or a rim that cuts across the leaf.',
'In question V047 both readers call the outline joined to the plant (reader b with doubt) and see no foot. Reader a sees a continuing outline, reader b none. I see the scalloped edge of the leaf run into the upper oval, a tapering piece, a second rim, and below it two lines that do not meet. The leaf hangs from the bent stalk that rises from the brown body of F007.',
'The leaf tip lies inside the rim and no bottom, foot or stand is drawn. That favours a plant part.',
'A second plant drawing with the same collars at a leaf tip would support it. A known small holder of this form would weaken it.','A parallel in which nested collars end a leaf or a shoot.',
'The two collars touch and enclose the tip of the leaf that hangs from the stalk of F007.',
'"Keep this detail within #7" is a fair working rule, not a proof that the collars are a plant part.','re-observation',
'scan 161 box 1080,1450,1330,1780 (f. 88r, collars) ; scan 161 box 700,900,1800,1900 (f. 88r, F007 with stalk and leaf)')
r('L113','Supported','The strand can be followed without a break up into the brown body of F036, and it ends free without running into F045. It has no top of its own, so there is no extra drawing 39.','high',
'If true: the strand joins the body of F036 at the top, passes the red roots of F045 and ends free. A tip of F045 would merge into its red roots. A separate drawing would have its own top.',
'Both readers (clear): followed upward it joins the drawing in the upper row. Both (doubtful only because the end is faint): it ends free. In the count both list it as a band that continues above the row. I followed it too: the tan band bends over the lower tip of the green leaf, runs down the right margin, is touched by red root tips, and ends as a pale tail near the worn corner.',
'Red root tips of F045 lie on the strand, and the outline is very faint at the last bend, so the lowest pale tail could be questioned.',
'A clear break in the band above the red roots, or a line from a red root into the lower tail.','A sharper view of the last bend at about x 8730 to 8870, y 3000 to 3280.',
'-','The record left the lower tip unassigned. Followed as one line, it is the free end of the strand of F036 and not a tip of F045.','re-observation',
'scan 162 box 8490,900,9020,3330 (f. 89r2, whole strand) ; scan 162 box 8100,500,9078,1500 (f. 89r2, join with F036) ; scan 162 box 8500,2700,9000,3400 (f. 89r2, free end)')
r('L114','Supported','Two drawn lines run from the green leaf down onto the top of the brown block. A separate drawing would show a gap.','high',
'If true: stalk lines join leaf and block. If the block were a separate drawing 228: a clear gap, or a stalk of its own.',
'Both readers (clear): two near-parallel lines arrive close together at the middle of the top. I see the same two lines leaving the green paint and ending at a small dark hollow in the top of the block.',
'The right end of the block is lost in the stained fold, so its full shape and anything that once stood beside it are unknown.',
'A second stalk or a second plant showing under the stain.','The right end of the block inside the worn fold.',
'-','-','re-observation','scan 181 box 2450,1000,2850,1350 (f. 102v2, leaf, lines and block)')
r('L115','Supported','Each root has its own stem, and the two stems nowhere join. One drawing would need one stem or a join.','high',
'If true: two stems that can be followed apart. If one drawing: both roots hang from one stem or meet below the leaf.',
'Both readers (clear): the stems stay separate along their whole visible length. I see the brown root with a stem that forks and reaches the green leaf at two places. The red root has a wide neck that ends in its own closed, toothed top just below the leaf.',
'A fold runs along the left side of the red neck, and the neck stands directly under the leaf, so the gap is small.',
'A line in the fold that joins the red neck to the forked stem.','-',
'-','-','new','scan 181 box 511,1423,903,2300 (f. 102v2, F229) ; scan 181 box 677,1508,1312,2411 (f. 102v2, F230) ; scan 181 box 500,1500,1000,2150 (f. 102v2, both stems)')
r('L116','Weakened','The green leaf need not be divided: both branches of the stem of F229 run into it, and no line joins it to F230. The neck of F230 ends in a closed top below it.','medium',
'If true: one green surface that both stems reach, or that neither clearly reaches. If it belongs to one of them: only one stem runs into it.',
'I see one leaf with one outline and no inner border. The forked stem of F229 enters its lower edge at two places. The neck of F230 has a closed, toothed top with bare parchment between it and the leaf. For question U040 both readers also say that the stem of the brown root rises to the green leaf and that the red root has its own neck with a ragged top below it. Neither was asked who owns the leaf. The large leaf farther right hangs on the next root.',
'A fold runs beside the neck of F230, the paint is worn there, and that neck stands exactly under a notch of the leaf. The leaf may have been meant to stand over both.',
'A line from the red neck to the leaf would restore the claim. Two blind readers who give the leaf to F229 alone would rule it out.','A direct blind question: which stems touch the green leaf?',
'The green leaf above F229 and F230 has one undivided outline, and only the stem of F229 is drawn into it.',
'The note that the green area is difficult to partition should say that the drawn stems give the leaf to F229.','exploratory',
'scan 181 box 500,1500,1000,2150 (f. 102v2, stems and lower edge of the leaf) ; scan 181 box 200,1100,1700,2700 (f. 102v2, whole group)')
r('L117','Supported','Every painted part can be reached from the junction along drawn lines, and no second stem rises. Several ingredients drawn together would show a part that stands apart or a second stem.','high',
'If true: one stem, one base, all arms and the leaf joined. If several things were drawn together: a gap between parts or a second stem.',
'Both readers (clear): every part is joined to the lines through the junction, and there is no other stem. I see the stem foot set into the root base, with the outlines of the blue arms running up to it on both sides, and the stem bending into the scalloped leaf.',
'The foot of the stem is closed by a dark rounded line, as if it were set into the base. The curled tip of the leaf runs into the fold.',
'A gap between stem and arms, or a second stem in the fold.','-',
'-','This settles only the drawing. It says nothing about the number of ingredients.','re-observation',
'scan 176 box 444,2349,2714,3625 (f. 99v, F114) ; scan 176 box 1450,2900,2050,3400 (f. 99v, junction)')
r('L118','Supported','One unbroken stalk leads from the hairy striped root to the leaves and hanging clusters. Two separate drawings would show a gap or two ends, and none is there.','high',
'If true: a continuous outline from root to branches. If root and branch were two drawings: a break in the long stalk or a separate base for the branch.',
'I followed the pale stalk from the top of the striped root to the right, round the bend and down to the wavy end. Leaves and clusters hang from it on drawn stalks. In a separate picture line-up both blind readers described it as one plant with arrow-shaped leaves on an arching stem and a thick hairy root. Two earlier records trace the same line. No blind question about the join was asked.',
'The stalk of the lowest leaf is very faint near its end, so that one leaf is joined less clearly.',
'A visible break in the long stalk between root and leaves.','A blind reading that follows the stalk (its outcome is hardly in doubt).',
'-','-','re-observation',
'scan 175 box 630,2500,2550,3530 (f. 99r, F094) ; scan 175 box 1500,2500,2500,3650 (f. 99r, branches and clusters)')
r('L119','Supported','The long band from the ochre swelling stops at the lower edge of the green leaf and does not reach the brown crown. Each part also has its own full-page twin elsewhere in the book, on two different pages.','high',
'If true: two roots, each with its own shoot, that only touch or overlap. If one plant: an outline that runs from the swelling into the crown.',
'Both readers (clear): no outline runs from swelling to crown; the band ends against the lower edge of the leaf, and both its edges stop at an unbroken leaf outline. I see the same. Blind line-ups of this review match F205 with f. 47v (90 and 92 points) and F206 with f. 32v (96 and 97 points). On f. 32v the same stepped root has the same long tail to the left, and there it ends free. On f. 47v the same crown with two and three points bears broad leaves and other flowers.',
'The band touches the leaf of F205, and with no gap between them the two drawings form one connected group of lines.',
'Lines of the band that go on inside the leaf or behind the crown arms, or a full-page plant that has both roots.','-',
'-','The caution "one plant remains possible" can be dropped: the long band is the tail of the root of F206, as on f. 32v.','new',
'scan 180 box 5100,100,8176,1700 (f. 102r2, F205 and F206) ; scan 180 box 6450,680,6850,950 (f. 102r2, band meets the leaf) ; scan 94 box 0,0,2932,3769 (f. 47v) ; scan 64 box 0,0,2849,3769 (f. 32v)')
r('L120','Supported','The leaf narrows into a stalk that is drawn into the neck above the brown crown of F205. The band of F206 only meets its lower edge.','high',
'If true: the narrow end of the leaf joins the neck of F205. If it belonged to F206: the narrow end or a stalk would join the long band.',
'Both readers (clear): the narrow end joins the pale neck. Reader b notes that the upper line of the stalk fades near the edge of the sheet. I can follow both lines of the stalk from the neck over the arch to the leaf; the lower one is unbroken. The full-page twin on f. 47v has the same crown and broad pointed leaves.',
'The upper line of the arch is faint near the edge of the sheet, and the band of F206 also touches the leaf.',
'A drawn stalk from the band into the leaf, or a break in the lower line of the arch.','-',
'-','The open request in comparisons.csv line 353 to trace the stalk first is answered: the leaf belongs to F205. This does not support the orchid name, which was tested separately and weakened.','new',
'scan 180 box 5503,302,6960,978 (f. 102r2, F205 with leaf) ; scan 180 box 5800,250,6750,950 (f. 102r2, neck, arch and leaf)')
r('L121','Supported','No line joins the hooked outline to F206 or to anything else, and it has no feature that names its owner. Only its place speaks for F206, and that does not decide.','medium',
'If the claim is true: an outline that stands free, with no stalk and no parallel that names it. If it were clearly part of F206: a stalk or a shared line.',
'I see an unpainted rounded outline with several hooked points under the blue flower. Bare parchment surrounds it on all sides. Two earlier separate records also found no attachment. A small green blade stands beside it at the crease (about x 7262 to 7305, y 819 to 1052), also without a visible stalk. No blind question was asked.',
'It lies between the flower and the root tail of F206 and nearer to them than to any other drawing. A crease runs close by and could hide a stalk. On f. 32v, the full-page twin of F206, small toothed buds stand near the flower.',
'A stalk found in the crease, or a clear match between this outline and a bud or leaf on f. 32v.','A close comparison with the buds and star leaves on f. 32v, and a flat view of the crease.',
'No drawn line joins the hooked outline to F206.','-','re-observation',
'scan 180 box 6970,770,7200,1000 (f. 102r2, hooked outline) ; scan 180 box 7080,450,7480,1150 (f. 102r2, crease and green blade)')
r('L122','Supported','The forked arrow is a leaf on a stalk of two drawn lines that comes out of the red spiral stem. F117 has no line to it; its lowest left leaf only touches the tip.','high',
'If true: a stalk from the arrow to the spiral. If it were part of F117: a stalk to the straight stem of F117.',
'I see the stalk leave the right side of the spiral and enter the fork of the arrow. Its tip touches the lower edge of the lowest left leaf of F117. The spiral bears other arrow leaves of the same form on the same kind of stalk. The leaves of F117 are toothed wedges on their own short stalks. Two project records say the same. No blind question was asked.',
'The tip of the arrow touches the leaf of F117, so at small size the two look joined.',
'A line from the arrow into the stem of F117.','-',
'-','-','re-observation',
'scan 177 box 850,350,1250,760 (f. 100r, arrow leaf and stalk) ; scan 177 box 604,206,1059,718 (f. 100r, F116) ; scan 177 box 948,96,1537,711 (f. 100r, F117)')
(A/'judges/a-21.tsv').write_text('\n'.join('\t'.join(x) for x in [H]+R)+'\n',encoding='utf-8')
