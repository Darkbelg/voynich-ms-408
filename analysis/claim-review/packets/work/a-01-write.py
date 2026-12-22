import re
from pathlib import Path
H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
PR='If it were a container: a mouth with its inner wall, a lid line or lifted lid, something inside, and a closed foot with no plant line. If it were a solid ornament: a top that runs on without a seam and no interior. If a plant part: an outline that continues into a stem or rootlets.'
CUP='Both readers code a stem with a spreading foot and a separate lid. That covered-cup shape was coded by both readers for 8 of 9 cups and for none of the 20 solid control objects (a few with a hidden top); the one other object that fits is a pyx.'
WHYC='The plant half of the rival does not fit, and the outline is that of a covered cup. But the sheet cannot show that the body is hollow: its container rule failed its own control, so a cup-shaped solid ornament is not excluded.'
WHYN='It is a separate made object and no plant part. Nothing excludes a container, but the container rule failed its own control, so a solid turned ornament of the same outline is not excluded.'
CH='A view into the body with contents or an inner wall, a lid drawn lifted, or an unmistakable copy of this object in use elsewhere would raise it. A close period picture of a finial or stand with the same sequence of parts would lower it.'
MI='A container rule that separates known hollow objects from known solid ones, applied to this drawing.'
CO='The earlier register counts it as a vessel; the container nature was assumed and stays unproved. The count should read: one free-standing vessel-shaped drawing.'
MADE='A free-standing made object with a closed base, not a plant part.'
CUPN='A free-standing made object, not a plant part, drawn with the outline of a covered cup: body, separate top, stem and spreading foot.'
B={}
def add(i,conf,why,obs,counter,nar,pl,co=CO,mi=MI,ch=CH): B[i]=dict(id=i,verdict='Still plausible',why=why,confidence=conf,prediction=PR,observations=obs,counterexample=counter,change=ch,missing=mi,narrower=nar,correction=co,kind='new',places=pl+f' ; analysis/claim-review/results/vq.tsv (row O-V{int(i[1:])-1:02d}) ; analysis/claim-review/results/objects.tsv (container row, V094 row)')
add('V002','high','Both readers see an open top, which speaks for a container. The ceiling still applies: the container rule failed its own control, and the green oval can also be a painted flat top.',
 'Both readers: stands free, open top with inner wall (one doubtful), closed bottom, three feet, no plant line, no lid. I see a thick double rim round a green oval with fine upright strokes, like the shaded inside of a wall. The object does not fit the cup profile, since neither reader coded a stem foot and there is no lid.',
 'For a stronger verdict: this is the only one of V01 to V13 with an open top and nothing standing in it. For a weaker one: the same kind of rim surrounds the green stem where it stands on the lower drum, so a rim round green does not always mean an opening.',
 'A free-standing made object, not a plant part, whose top both readers see as an open mouth.','scan 161 box 199,244,609,1295 (f. 88r) ; scan 161 box 270,260,480,480 (f. 88r, the top)')
add('V003','high',WHYN,
 'Both readers: a separate top set inside the rim with a knob, closed bottom, three feet, no continuing outline, no rootlets. They differ on the opening (one lid only, one lid and doubtful opening) and on the stem foot. Both code an overlap with the neighbouring plant. In the enlarged view the red-brown root comes up against the right edge of the collar and does not run into it.',
 'The red peak with its knob rises like the tip of a turned finial, and no inside is shown.',MADE,'scan 161 box 211,1291,625,2342 (f. 88r) ; scan 161 box 440,1720,640,2060 (f. 88r, contact with the root)')
add('V004','high',WHYC,
 CUP+' One reader adds a doubtful opening with an inner wall, the other does not. I see a green stopper-like top standing inside a double rim, and a green stem standing in a ring foot whose far inner wall is hatched.',
 'Three tops stand one inside the other up to the green tip, as on a turned finial. The hollow part that is drawn most clearly is the foot, not the body.',CUPN,'scan 161 box 227,2338,621,3410 (f. 88r) ; scan 161 box 260,2320,520,2720 (f. 88r, the top)')
add('V005','high',WHYN,
 'Both readers: stands free, separate top (one adds a doubtful opening and inner wall), closed bottom, three feet, no plant line. Neither codes a stem foot, so it does not fit the cup profile. I see a green cone inside a double rim with a rod and ball rising from it, and stacked red drums on three toothed feet.',
 'The rod with its ball and the stacked drums would suit a finial or stand equally well. The rod stops open, without a tip, just under the upper edge of the page.',MADE,'scan 162 box 484,169,838,1175 (f. 88v) ; scan 162 box 560,60,720,420 (f. 88v, the rod)',
 co=CO+' The note speaks of a long spike, but no tip is drawn or left: two lines stop just under the page edge.')
add('V006','high',WHYN,
 'Both readers: stands free, a separate top with a knob on a stalk set inside the rim (doubtful), two tiers, three leafy feet, closed bottom, no inside shown, no plant line. I see the same: a buff surface within the rim of the small upper drum, from which the stalk rises.',
 'No inside and no opening is shown. A small stand or foot of an ornament could look the same. A squat drum with a knobbed top is however an ordinary shape for a lidded box.',MADE,'scan 162 box 501,1167,916,1841 (f. 88v)')
add('V007','medium',WHYN+' The two readers also differ on the top.',
 'Both readers: stands free (one doubtful), symmetric, no plant line, no rootlets, spike on top. They differ on the top (doubtful opening with a level inside, against doubtful lid with nothing shown) and on the lower end (strands under a closed bottom, against closed). I see a buff oval inside a beaded rim with a stalk in its middle, and a closed plate above the green points.',
 'Tiers narrowing to a spike and a fringe of points would suit a finial or a decorative stand. The green points could be taken for leaves, but they hang from a closed plate.',MADE,'scan 162 box 462,2022,933,3258 (f. 88v) ; scan 162 box 520,2840,820,3180 (f. 88v, the foot)')
add('V008','high',WHYC,
 CUP+' No inside is shown. I see a rounded pale bowl on a ringed stem, a rim with a projecting lip, and two banded tiers above it with a small spike.',
 'The upper tiers are as large as the bowl, so the drawing could be one solid turned piece. No inside is shown.',CUPN,'scan 162 box 2857,203,3133,972 (f. 89r1)')
add('V009','high','The best rival, a fruit on a root, does not fit: both readers see a closed foot, a separate top and no rootlets. A solid ornament of cup shape is still not excluded, because the container rule failed its own control.',
 CUP+' Neither reader codes roots, rootlets or a continuing outline. I see the oval sitting in a small dish on a straight stem. The foot spreads in folds that end in one closed scalloped edge. The top is a pale ball with a spike.',
 'The folds of the foot look like roots at first sight, and the smooth red oval looks like a fruit. No opening is shown and the top could be one solid finial.',CUPN,'scan 162 box 2895,1115,3194,1901 (f. 89r1) ; scan 162 box 2880,1640,3240,1930 (f. 89r1, the foot)',
 co=CO+' The note that the foot resembles roots should add that both readers see a closed foot.')
add('V010','medium','Both readers see an opening with an inner wall on the lower cup, and the whole has the covered-cup outline. The container rule failed its own control, so this stays below Supported. Whether it is one object or two is not settled here and belongs to V128.',
 CUP+' Both also code an opening with an inner wall (one doubtful). I see hatching inside the far rim of the lower red cup on both sides of a pale cone that rises out of it to the dotted oval. On the separate one-or-two question both readers see part of a rim on the lower section (for two) and a neck without a foot under the oval (for one), all doubtful.',
 'The dotted oval in its frame has no lid function that can be seen, and a display frame on a cup-shaped foot is possible. If there are two vessels, the claim names one too few.',
 'A free-standing made object, not a plant part. Its lower part is drawn as a stemmed cup with a visible inner rim, and something stands in it.','scan 162 box 2887,1906,3254,3310 (f. 89r1) ; scan 162 box 2880,2300,3260,2800 (f. 89r1, neck and rim) ; analysis/shelf-study/vessels.md (Arrangement and apparent contents)',
 co='The register counts it once as a vessel. The container nature was assumed, and the one-or-two question should stay marked as open.',mi='The line where the pale cone meets the inside of the lower cup: does it end as a foot or lid, or run on into the cup?')
add('V011','high',WHYC,
 CUP+' No inside is shown. I see a green-streaked cone set within the rim of a straight striped bowl, with a ringed stalk and a disc-shaped knob, on a slender stem and broad foot.',
 'No inside is shown and nothing is drawn lifted. Among V01 to V13 this is however one of the plainest covered-cup outlines.',CUPN,'scan 162 box 5246,259,5648,1154 (f. 89r2)')
add('V012','high',WHYN,
 'Both readers: stands free, separate lid with a spike, one swelling, closed bottom, no plant line. They differ on the foot (stem foot and three feet, against three feet only), so only one reading fits the cup profile. I see a green cap with a scalloped edge over a ribbed bowl, a ring, a short stem and a low foot with three arms.',
 'No inside is shown. The ribs curve together at the bottom like the veins of a bud, but a ring and a made foot follow below.',MADE,'scan 162 box 5246,1137,5631,1815 (f. 89r2) ; scan 162 box 5250,1650,5600,1950 (f. 89r2, the foot)')
add('V013','medium',WHYN+' Here the two readers also differ on whether there is a lid at all.',
 'Both readers: stands free, two swellings on one axis, stem and toothed foot, spike, closed bottom, no opening, no inside, no plant line. One codes a separate lid, the other a doubtful top without a seam and calls it an ornamental stand. I see a line right across the lower bulb at its widest, with a small overhang at the right. That could be the edge of a lid or only a moulding.',
 'This is the weakest container case among V01 to V13. Two closed bulbs on one shaft with a spike suit a turned finial or stand at least as well as a cup.',MADE,'scan 162 box 5246,1802,5640,2623 (f. 89r2)',mi='Whether the line across the lower bulb is a lid edge or a moulding, compared with period covered cups that have a second bulb in the lid.')
add('V014','high',WHYC,
 CUP+' No opening and no inside are shown. I see a ribbed egg-shaped upper part sitting within a double collar above a green cup-shaped part, then a ring, a thin stem and a broad disc foot.',
 'The ribbed part takes up most of the height above the stem, so what could hold something is small or not visible. A solid egg-shaped finial on a foot is possible.',CUPN,'scan 162 box 5229,2597,5653,3453 (f. 89r2)')
Path('judges/a-01.tsv').write_text('\n'.join(['\t'.join(H)]+['\t'.join(B[i][h] for h in H) for i in sorted(B)])+'\n')
