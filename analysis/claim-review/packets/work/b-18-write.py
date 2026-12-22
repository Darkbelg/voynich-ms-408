from pathlib import Path
A=Path('./analysis/claim-review')
H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
C='analysis/dictionary/10-review/visual/checks/'
R=[]
def r(*a):
    assert len(a)==13,(a[0],len(a)); R.append(a)
r('L058','Supported','All nine clipped ends match the ends of nine successive lines right of the flower on f94v, in the same order and with the same gaps. They lie on a leaf edge that is separate from f95v2.','high',
 'The clipped marks lie left of a leaf edge, and each one has a complete counterpart at the same height on the page before. Marginal writing would lie on the f95v2 parchment and have no such partner.',
 'I put the left edge of scan 171 beside scan 170. Three ends, a gap, two ends, a gap and four ends repeat with the same final shapes. A leaf edge at about x 60-100 separates them from f95v2. The one short line of the block (scan 170, near y 790) does not reach the visible strip, as expected. The project reader recorded the nine ends before comparing (171-detail.md).',
 'The strip is under 50 pixels wide, so each single end shows only one or two forms. The match rests on the series.',
 'A line end on the strip without a partner on f94v.','None needed. A photograph with the leaf turned less far would show more of each line.',
 'The nine clipped ends on scan 171 repeat lines on f94v, the leftmost panel of scan 170.',
 'The record names f95r as the source. The boxes at x 2580-2861 of scan 170 lie on f94v.','re-observation',
 'scan 171 box 0,480,100,1260 (left edge) ; scan 170 box 2580,496,2861,1296 (f. 94v) ; analysis/dictionary/10-review/visual/checks/171-detail.md (independent first inspection)')
r('L059','Supported','The strip shows the same two lines, the same scalloped drawing with blue dashes and the same dark specks as the left margin of f86v3. This can be followed on all ten scans.','high',
 'Each scan shows a leaf edge with the same long line, the scalloped drawing above it and the fringed drawing below it, in the order found on f86v3. Writing of the visible page would change from scan to scan and lie on that page.',
 'I looked at the strip on scans 160, 162, 164, 166, 168, 170, 172, 174, 178 and 180, and turned scan 160 beside scan 157. On scan 160 both lines and the drawing agree along their whole length. On the later scans the strip gets narrower, but the scallops, two dark specks and the tall marks stay in place.',
 'On scans 172 to 180 only tips of the marks are left. There the link rests on the drawing, the specks and the steady position, not on whole lines.',
 'A scan where the strip shows a mark that f86v3 lacks at that height.','None needed.','-',
 'The older note that called the correspondence uncertain (reconstruction/10-checks/private/02.md) can be closed for these ten scans.','re-observation',
 'scan 157 box 2280,300,2650,3100 (f. 86v3) ; scan 160 box 300,300,620,3000 (left strip) ; scan 162 box 230,300,520,3000 (left strip) ; scan 172 box 100,300,320,1300 (left strip) ; scan 180 box 100,300,400,1300 (left strip)')
r('L060','Supported','The strip repeats the outer right part of f84v in several independent ways: line ends, the edge of the scaly form at the top, the blue-edged pool and the crease.','high',
 'Drawing and line ends at the right of f84v return in the same order on a separate leaf edge at the left of scan 155. An unknown page would not agree in both drawing and lines.',
 'I put scan 155 beside scan 154. The dotted scales at the top right, the edge of the blue pool, four short line ends, a gap and a second group of line ends all recur in the same order. A leaf edge at about x 70-100 separates them from f85r1.',
 'The strip is squeezed by the curve of the leaf, so one fixed scale does not fit it.',
 'A mark in the strip that is missing from the right side of f84v.','None needed.','-',
 'The eight marks linked to scan 158 are on the right side of scan 155 (x 2415-2550), so they do not conflict with this claim.','re-observation',
 'scan 155 box 0,150,100,2750 (left strip) ; scan 154 box 2320,150,2720,2750 (f. 84v, right side) ; analysis/reconstruction/04-foldouts/folds.md (section 154 and 155)')
r('L061','Supported','After a half turn the upper right corner of the foldout shows the whole drawing and both short lines that are cut off on scan 157.','high',
 'Turned by half, the corner of scan 158 shows the same slanting outlines, brown stain, fringe, wavy bands, heavy lower line and the starts of two lines. Separate marks of f86v5 would end at its own edge.',
 'I turned the corner of scan 158 and put it beside scan 157. All these parts agree in shape, order and distance. On scan 157 the edge of the f86v5 leaf cuts both lines. On scan 158 they run on.',
 'None found. The strip on scan 157 is an ordinary view of the folded sheet.',
 'A part of the strip that is absent from the corner of scan 158.','None needed.','-','-','re-observation',
 'scan 157 box 130,2600,335,3270 (left edge) ; scan 158 box 7220,320,7925,1220 (f. 86r6, turned by half) ; analysis/reconstruction/04-foldouts/folds.md (section 157 and 158)')
r('L062','Ruled out','The page can be identified. The fragment is the left margin of f76v: the lower left end of the scaled form over the upper woman, the twisted strand under it and her hand.','high',
 'If the page were really unknown, no page in the scans would repeat the scallops, the twisted strand and the small mark below them.',
 'I put scan 156 beside scan 138 (f76v). The scallop loops, the open oval at their lower end, the twisted strand and a hand with separate fingers agree one by one. Further down, a dark dot, a small peak, a wavy line and the lower edge of the tube at the lower woman also agree. An earlier project note already names f76v (156-detail.md, line 41).',
 'The fragment is cut off on its right side, so only the left part of the drawing can be compared. More than six separate parts still agree.',
 'A second page with the same series of forms at the same heights.','None needed.',
 'The scalloped edge fragment on scan 156 repeats the left margin of f76v (scan 138).',
 'folds.md leaves the parent page open, but the project had already matched the strip to f76v in 156-detail.md. That match is right.','re-observation',
 'scan 156 box 480,850,660,2100 (left strip) ; scan 138 box 300,700,740,1990 (f. 76v, left margin) ; analysis/dictionary/10-review/visual/checks/156-detail.md (line 41) ; analysis/reconstruction/04-foldouts/folds.md (Other limits)')
r('L063','Ruled out','The sliver does not repeat f70r2. It repeats f69v, the wheel with blue and green tubes at the left of scan 126. The second half of the claim, that it is not part of the fish wheel page, is right.','high',
 'If it were f70r2, the sliver would show the points of the blue star with a face, or the line ends of the paragraph at the far right. If it were the fish wheel page, its marks would lie on that parchment.',
 'I put the sliver beside all three panels of scan 126. It shows blue and grey-green tubes with dark green ends, the star-dotted centre with pale curved arms and the writing around them. All of this agrees with the right half of the f69v wheel. f70r2 has a blue eight-pointed star with a face and no green-ended tubes. A leaf edge separates the sliver from the fish wheel page. The ten links in overlaps.json point to x 1710-2113 of scan 126, which is f69v.',
 'Scan 126 is the right photograph, so the error is only in the name of the panel.',
 'Nothing likely. A sliver with parts of the star with a face would be needed.','None needed.',
 'The left sliver on scan 127 repeats the right half of the f69v wheel (scan 126) and is not part of the fish wheel page.',
 'The claim names f70r2, but the linked boxes and the picture lie on f69v. The inventory names only scan 126, which is correct.','exploratory',
 'scan 127 box 0,600,150,2800 (left sliver) ; scan 126 box 1300,500,2300,3000 (f. 69v) ; scan 126 box 5340,500,8886,3000 (f. 70r2, no match) ; analysis/dictionary/10-review/visual/overlaps.json (lines 367-376)')
r('L064','Supported','Scan 150 shows the whole object in the right margin of f82v. The left edge of scan 151 shows the same object squeezed at a leaf edge that is separate from f83r.','high',
 'The object is complete on f82v beside the same line ends, and on scan 151 it lies left of the leaf edge. A drawing of f83r would lie on its parchment and be absent from f82v.',
 'I put both edges side by side. The blue filled basin with a standing leg and a hand, the row of small arches under the rim, the ring, the narrower second part and the foot recur. The line ends beside them recur in the same order. Two scaled forms of f83r begin right of the leaf edge.',
 'None found.','A trace of the object on the f83r parchment itself.','None needed.','-',
 'The object is a basin with blue in it and a person standing in it, on a stem in stages. "Clipped banded vessel" describes only the cut view.','re-observation',
 'scan 151 box 0,500,75,1105 (left edge) ; scan 150 box 2470,500,2680,1125 (f. 82v, right margin) ; analysis/dictionary/10-review/visual/checks/151-detail.md')
r('L065','Supported','The tip lies on the leaf underneath, just beyond the edge of f10r. It has the shape, tan colour and position of the root end on f11r.','high',
 'The tip lies outside the leaf edge of f10r, and f11r has the same point at the same height. A root of f10r would reach the edge from the inside.',
 'I put both corners side by side. The leaf edge of f10r cuts the tip and there is no outline on the f10r side. On f11r the tip has the same slanting top, flat lower side and trace of tan. Its distance to the next leaf edge and the stains around it also agree.',
 'Only a small tip can be seen, about 45 pixels wide. The match rests on shape and position together.',
 'An outline on f10r that meets the tip at the edge.','None needed.','-','-','re-observation',
 'scan 21 box 2420,3290,2490,3350 (beside f. 10r) ; scan 23 box 2290,3190,2460,3380 (f. 11r, right end of the root)')
r('L066','Supported','The two small round-headed shapes left of the gutter are the last two in the row at the right side of the f15v drawing. They lie on the f15v leaf.','high',
 'Both shapes are at the right end of the f15v drawing, at the same height, and nothing crosses the gutter. A part of the f16r plant would continue across the fold or lie right of it.',
 'I put both sides side by side. The round dotted head on a stalk and the lower small lobe with its curved lower outline are the same. The gutter with sewing holes and blank parchment lies between them and the writing of f16r.',
 'None found.','A line that crosses the gutter from the f16r plant.','None needed.','-','-','re-observation',
 'scan 31 box 0,620,70,770 (left of the gutter) ; scan 30 box 2500,615,2704,858 (f. 15v)')
r('L067','Supported','The flower has a real hole with a worn rim. The ink in it agrees with two lines of f51r in shape and spacing, and even a grey stain beside the third form is there.','high',
 'The ink stops at the rim, and the same forms stand on f51r at the same place, scale and distance between lines. A label in the flower would be whole and would not repeat f51r.',
 'I put the hole beside f51r. The upper line shows a looped upright, an open curve and a barred round form. The lower line shows a short stroke and a double loop. On f51r the same forms stand below each other at the same spacing. On f50v the hole shows a green shape and pale parchment from the leaf below, so it goes through.',
 'The rim cuts the first and last forms, so not every stroke can be compared.',
 'Ink on f50r that crosses the rim of the hole.','None needed.',
 'The hole shows parts from the middle of rows 13 and 14 of f51r.',
 'The record says the end of row 13. It is a group in the middle of that row, and part of row 14 also shows.','re-observation',
 'scan 99 box 1000,1371,1176,1591 (f. 50r) ; scan 101 box 950,1380,1126,1600 (f. 51r) ; scan 100 box 1940,1390,2050,1580 (f. 50v) ; analysis/dictionary/10-review/visual/checks/099-detail.md (lines 18-29)')
r('L068','Supported','The dark hole shows a piece of the ring of f73r: the same run of marks between two circle lines, with the same limbs of a figure ending at the inner line.','high',
 'The marks lie deeper, in shadow, stop at the torn rim and have the same neighbours on f73r. Writing on f72r1 would lie on its surface and be cut by the hole.',
 'I put both places side by side. One S-shaped form, a row of small open curves and a closing looped form stand between a dotted line and a solid line. Left of the dotted line are the lines of a leg and a foot. All agree on f73r in place and size. The torn rim cuts the ring and the figure of f72r1. The other side of the leaf (scan 132) has the hole at the matching place.',
 'The view in the hole is dark, so faint strokes cannot be checked.',
 'A mark in the hole that f73r lacks at that place.','A lighter ordinary photograph of the hole. It is not needed for the verdict.','-',
 'The two pictures match without turning. The quarter turn in the note only makes the marks easier to compare. The older entry "source unresolved" can be closed.','re-observation',
 'scan 130 box 2705,1238,2854,1440 (f. 72r1) ; scan 133 box 610,1566,742,1774 (f. 73r) ; scan 132 box 2120,1500,2380,1770 (the hole from the other side)')
r('L069','Supported','There is a hole with a clean rim, visible from both sides. The four pieces of ink in it agree with two lines of f83r in shape, thickness and place.','high',
 'The strokes stop at the rim, the hole is there on f82v too, and f83r has the same strokes at nearly the same coordinates. Ink on f82r would run over the rim or form a finished mark.',
 'I put the three places side by side in the same pixel box. The feet of one form and the left curve of the next stand in the upper line. A bar with its right foot and an open curve stand in the lower line. All agree on f83r with a small shift. On f82v the round rim is clear and shows blank parchment. The measured match (0.900 and 0.921) comes from the project record. I did not repeat it.',
 'A dark speck sits just outside the upper right rim on f82r. It belongs to that page and is not one of the four pieces.',
 'A stroke on f82r that continues one of the four pieces beyond the rim.','None needed.','-',
 'It is a hole and not a drawn disc with black marks, as Bouchard describes it.','re-observation',
 'scan 149 box 1880,1174,1950,1248 (f. 82r) ; scan 151 box 1830,1130,2000,1300 (f. 83r) ; scan 150 box 847,1180,914,1256 (f. 82v) ; analysis/parallel/review/scope/README.md (The opening on f82r)')
r('L070','Supported','The arc and the left rays lie on the leaf to the right of the gutter and agree with the last star in the margin of f103r. Stain, small hole and specks beside it agree as well.','high',
 'The strokes lie right of the fold, and f103r has the same arc and rays at the same distance from the fold. A mark of f102v1 would lie left of the fold.',
 'I put both edges side by side. The long arc over the star, the two left rays and a trace of the dark upright at the picture edge agree. So do the brown stain, the small hole and a dark speck. On f103r no other star follows further down the margin.',
 'The photograph cuts the star, so only its left part can be compared.',
 'The same arc and rays on the f102v1 side of the fold.','None needed.','-','-','re-observation',
 'scan 182 box 2790,2920,2838,3060 (right edge) ; scan 183 box 276,2952,419,3119 (f. 103r, last star)')
(A/'judges/b-18.tsv').write_text('\n'.join('\t'.join(x) for x in [H]+R)+'\n',encoding='utf-8')
