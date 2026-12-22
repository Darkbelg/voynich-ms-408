R=[]
def add(n,a,s,t):
    assert not any(c in a+t for c in '\t\n'); assert len(t.split())<=30,(n,len(t.split())); R.append((n,a,s,t))
B='(e) breasts drawn'
add('Cs406','; '.join([
'PARTS 1 AND 2 (hands: L = image-left, R = image-right; knee = more than half of the thigh shows above the cut)',
f'A1 r1c1 5.1 2.6: (a) knee, (b) drawn rim of tub, (c) L inside a tube mouth, R inside a tube mouth, (d) no loose object, {B}, clear',
f'B1 r1c2 1.7 1.5: (a) knee, (b) drawn rim line, two short leg strokes run on below it, (c) L inside a tube mouth, R in the end of a scalloped band, (d) no loose object, {B}, clear, level and R hand doubtful',
f'C1 r1c2 8.6 1.8: (a) not cut off, both feet drawn in the tub, (b) nothing, (c) L on its own knee, R on its own thigh, (d) no loose object, {B}, clear',
f'D1 r2c1 4.9 2.2: (a) knee, (b) drawn rim of tub, (c) L inside a tube mouth, R inside a tube mouth, (d) no loose object, {B}, clear',
f'E1 r2c2 8.3 3.0: (a) knee, (b) drawn rim of tub, (c) L inside a tube mouth, R on its own hip, (d) no loose object, {B}, clear',
f'F1 r3c1 6.2 3.7: (a) knee, (b) drawn rim of a tub that stands in the green field, (c) L free, R on another figure (arm of F2), (d) no loose object, {B}, clear',
f'F2 r3c1 7.3 4.0: (a) knee for the L leg; the R leg is bent with its shin drawn down towards the ankle, (b) surface of the green field, (c) L on the rim of the tub of F1, R on its own knee, (d) no loose object, {B}, doubtful for the level',
f'F3 r3c2 5.7 4.1: (a) knee, (b) drawn rim of a tub that stands in the same green field, (c) L and R both on the outer edge of a forked tube, (d) no loose object, {B}, clear',
'PART 3 (hands = hands on or in something other than the own body)',
'A: heads 1-1, knee 1, hands 2, breasts 1, clear','B: heads 1-1, knee 1, hands 2, breasts 1, clear','C: heads 1-1, not cut off 1, hands 0, breasts 1, clear','D: heads 1-1, knee 1, hands 2, breasts 1, clear','E: heads 1-1, knee 1, hands 1, breasts 1, clear','F: heads 3-3, knee 3, hands 4 (F1 1, F2 1, F3 2), breasts 3, clear, level of F2 doubtful',
'page: knee 7, not cut off 1, hands 11, breasts 8, beard or male genitals 0','total 8-8 || clear']),'clear','Two counts agree at 8. Left out: figure parts on other leaves showing at the left edge and the facing page at the right edge.')
add('Cs217','none of these, with at least one ankle or foot visible || clear','clear','C1 only: both feet drawn in the tub. No cut, blade or drops at the skin; a dark ink spot lies at the tip of the image-left foot.')
add('Cs241','no figure sits on a seat, stool or bench || clear','clear','Seven figures stand in tubs or a basin, F2 in the green field. C1 bends one leg in the tub, but no seat is drawn.')
add('Cs426','writing on both sides of it in the same line','clear','Several ink runs stand to the left and to the right of box A on the same line.')
add('Cs164','B','clear','B is on the first line of the main block; A is far lower, beside the tub at the left.')
add('Cs456','; '.join([
'PARTS 1 AND 2 (hands: L = image-left, R = image-right; knee = more than half of the thigh shows above the cut)',
f'A1 r1c1 1.4 1.8: (a) hip, upper thighs show, (b) drawn scalloped rim of a basin, (c) L reaches behind an upright tube into the fold, on or beside its outer edge, R on the outer edge of a tube just below its mouth, (d) no loose object, {B}, clear, L hand doubtful',
f'B1 r1c1 1.6 5.0: (a) knee, legs bent, (b) drawn scalloped rim of a basin, (c) L on the outer edge of an upright tube at the fold, R on the raised lip of its own basin, where a loop with a chain and star also begins, (d) no loose object certain, not at the groin, {B}, clear, R hand doubtful',
f'C1 r2c1 1.8 1.2: (a) hip, upper thighs show, (b) drawn rim, a thick yellow band, (c) L on the narrow lower end of the funnel that comes from the basin of B1, R on the outer edge of its own enclosure, (d) no loose object, {B}, clear',
f'D1 r2c1 1.7 6.0: (a) knee, about half of the thighs shows, (b) drawn rim with a red band, (c) L on its own hip or behind the back, R on the outer edge of the arched tube or stream, (d) no loose object, {B}, clear, level doubtful between hip and knee',
f'E1 r2c1 8.0 7.0: (a) knee, more than half of the thighs shows, (b) drawn rim of a tube-like vessel, (c) L raised inside the falling lines of the arched stream, R on its own hip close to the rim, (d) no loose object, {B}, clear, level and R hand doubtful',
'PART 3 (hands = hands on or in something other than the own body)',
'A: heads 1-1, hip 1, hands 1-2, breasts 1, clear','B: heads 1-1, knee 1, hands 2, breasts 1, clear','C: heads 1-1, hip 1, hands 2, breasts 1, clear','D: heads 1-1, knee 1 (or hip), hands 1, breasts 1, level doubtful','E: heads 1-1, knee 1 (or hip), hands 1-2, breasts 1, level doubtful',
'page: hip 2-4, knee 1-3, hands 7-9, breasts 5, beard or male genitals 0','total 5-5 || clear']),'clear','Two counts agree at 5, each in its own vessel. D1 has legs inside a vessel with a scaly tail, so not marked mixed. Facing page left out.')
add('Cs071','no ankle or foot is visible on this page || clear','clear','All five bodies are cut by a rim between hip and knee. The fringed ends lower down belong to the vessels.')
add('Cs271','no figure sits on a seat, stool or bench || clear','clear','All five are inside the wide mouth of a basin or vessel. B1 has bent legs, but no seat is drawn.')
add('Cs232','writing only to its right: it begins its line','clear','Left of box A there is only the drawing; the line runs on to the right.')
add('Cs214','B','clear','B is on the first line; A is far lower, at the start of the third block.')
open('readers/counts/b-c19.tsv','w').write('n\tanswer\tsure\tnote\n'+''.join('\t'.join(r)+'\n' for r in R))
