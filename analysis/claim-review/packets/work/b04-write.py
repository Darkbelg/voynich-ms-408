R=[
("P2093","wholly inside box H","clear","All four corners of R lie well within the corners of H."),
("P2026","wholly outside box A","clear","K sits in the top line of writing; A begins far below, in the lower part of the page."),
("P2071","point B","clear","B is on the star above the upper animal, A on the star below the lower one."),
("P2004","alike: the same number of points on both (3)","clear","All four small blades end in three points; so do the larger shoot's typical blades. The broad lower right mass shows about six, perhaps two blades overlapping."),
("P2049","wholly outside box A","clear","V lies far to the left of the left edge of A."),
("P2094","the mouth or head of one of the two animals in the centre","clear","Thin line from the star's upper ray runs right, loops up and back, and ends at the mouth of the lower animal."),
("P2027","1. at the fold / at the right-hand limit; 2. at the fold / at the right-hand limit; 3. at the fold / clearly before it; 4. at the fold / at the right-hand limit; 5. at the fold / at the right-hand limit; 6. at the fold / clearly before it; 7. at the fold / at the right-hand limit; 8. at the fold / at the right-hand limit; 9. at the fold / at the right-hand limit; 10. at the fold / clearly before it; total 10-10","doubtful","Lines 6, 8, 9 start slightly in, by less than a word. Line 1 has only faint marks nearest the fold. Right limit drifts slightly left downward."),
("P2072","A, B, D, E, F, G, H, I; total 8-9","clear","C has one hand at the hip; only a pale thin line without a visible hand runs from its chest to the star."),
("P2005","1. middle 25%, width 1.5%; 2. middle 35%, width 5%; 3. middle 52%, width 0.5%; 4. middle 57%, width 2%; 5. middle 65%, width 1.5%; 6. middle 73%, width 1%; apart from the main line: one small ring above it, middle 45%; nothing below; total 6-6","doubtful","Gap 2 is clearly widest. Gap 3 is hairline, the shapes almost touch. Gap 5 measured at the foot; a loop overhangs it. Dots above not counted as writing."),
("P2050","in roots of its own","clear","Three stalks meet in a short neck that splits into thin strands ending in its own swollen roots, well apart from the right-hand roots."),
("P2095","they are apart","clear","A hair-fine root line of the right drawing passes below the coiled root and fades out without reaching it; leaf tip and flower spikes also stay apart."),
("P2028","none: all alike","doubtful","Body outlines are equally pale brown in all six. Darker strokes on hair, headband and breast vary; A has fewest, but its body line is like the others."),
("P2073","1. 14%, broad end nearer the fold, upward; 2. 35%, broad end nearer the fold, upward; 3. 52%, broad end nearer the fold, upward; 4. 67%, broad end nearer the fold, upward; 5. 80%, broad end nearer the fold, upward; 6. 88%, broad end nearer the fold, upward; total 5-7; come together at about 120%","doubtful","Fan of blades, tips up and right; 1-3 faint, 4-5 green, 6 narrow, a stub below it. Nearly parallel, so meeting height is rough (100-150)."),
("P2006","box B","clear","C lies inside all four sides of B; A begins to the right of C, D ends above and left of it."),
("P2051","they are apart","clear","Bare parchment separates the rightmost root of B from the leftmost root of A; both run to the lower page edge, nothing visible joins them."),
("P2096","point A","clear","A is clearly lower than B, C and D, which are nearly level."),
]
for r in R: assert len(r[3].split())<=30,(r[0],len(r[3].split()))
open('readers/place/b-place2-04.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in R))
