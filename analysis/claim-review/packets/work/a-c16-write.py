rim='a drawn rim or wall in front of the body'
O='on another figure';IN='inside a vessel, a tube mouth, falling lines or an enclosure other than its own';H='holding a loose object';F='free, on its own body, or hidden';R='on the rim or outer edge of a vessel, tube mouth or enclosure'
BR='breasts drawn'
def head(g,place,lvl,cut,h,d,e,s,flag=''): return f"{g}: {place}{(' '+flag) if flag else ''}, (a) {lvl}, (b) {cut}, (c) {h}, (d) {d}, (e) {e}, {s}"
NO='no loose object'
a=[
head('A1','r1c1 5.5 2.0','knee',rim+' (tube mouth)',f'left arm in the picture {F} (hangs beside the tube); right arm {H} (cross-shaped)','nearer end points away from the body, at own groin no',BR,'clear'),
head('B1','r1c1 4.5 6.0','not cut off, the whole body is drawn (lies in a wide tube mouth, lower legs reach out over its edge)','nothing',f'upper arm {H} (open ring with a small knob); lower arm {R} (forearm crosses the rim, hand lies against the outside of the tube)','nearer end points away from the body, at own groin no',BR+' (one, small, in profile)','doubtful'),
head('C1','r2c1 5.5 4.5','hip',rim+' (tube mouth; the lines of the thighs run down to it, level between hip and knee)',f'left arm in the picture {IN} (blue opening in the side of the tube); right arm {F} (hangs)',NO,BR,'doubtful'),
head('D1','r3c1 6.0 5.0','hip',rim+' (dark curved edge of the spotted fish-shaped part, which has a tail fin and stands in the green field)',f'right arm in the picture {F} (hangs in its own green field); left arm {F} (no separate hand visible, ends at the curved edge)',NO,BR,'doubtful','mixed'),
'GROUPS: A heads 1-1, knee 1, hands on or in something 1, breasts drawn 1, clear',
'B heads 1-1, not cut off 1, hands on or in something 2, breasts drawn 1, doubtful',
'C heads 1-1, hip 1, hands on or in something 1, breasts drawn 1, doubtful',
'D heads 1-1 (mixed), hip 1, hands on or in something 0-1, breasts drawn 1, doubtful',
'PAGE: heads counted downwards 4, upwards 4 (3 human and 1 mixed), clear','total 4-4']
gl=rim+' (the ground line)'
b=[
head('A1','r1c1 1.5 1.5','ankle',gl,F+' (no hand visible, long hair over the arms)',NO,BR,'doubtful'),
head('A2','r1c1 2.0 1.5','ankle',gl+' (standing leg; the toes of the raised leg are drawn on the line)',f'upper arm {F} (raised); lower arm {H} (round, with a small point)','nearer end points away from the body, at own groin no',BR,'doubtful'),
head('A3','r1c1 4.0 1.5','ankle',gl+' (leg lines run slightly past it)',f'left arm in the picture {F} (raised); right arm {F} (behind own hip)',NO,BR,'doubtful'),
head('A4','r1c1 5.5 1.5','knee',gl,f'left arm in the picture {F}; right arm {F} (on own hip)',NO,BR,'clear'),
head('A5','r1c1 7.5 1.5','knee',gl,f'both hands {F} (stretched to the right)',NO,BR,'clear'),
head('A6','r1c1 9.0 1.0','not cut off, the whole body is drawn (stands on or in a low blue tub, both feet drawn)','nothing',f'left arm in the picture {F}; right arm {F} (on own raised knee)',NO,BR,'clear'),
head('A7','r1c2 2.5 2.0','hip',gl,f'both hands {F} (not visible, red striped garment)',NO,BR+' (one, in profile)','doubtful'),
head('A8','r1c2 4.0 2.5','chest',gl+' (just under the breasts)',f'both hands {F} (forearms end at the line)',NO,BR,'clear','part'),
head('A9','r1c2 5.5 1.5','not cut off, the whole body is drawn','nothing',f'right arm in the picture {F} (hand at own hip, a dark hook-like stroke behind it is unclear); other hand {F} (not visible)',NO,BR,'doubtful'),
head('A10','r1c2 6.5 1.0','not cut off, the whole body is drawn (one foot runs into the page edge)','the page edge or damage for that foot only, otherwise nothing',f'left arm in the picture {O} (upper arm of A9); right arm {F} (at own waist)',NO,'chest or groin shown and none of these drawn (short pleated skirt)','doubtful'),
head('B1','r2c1 1.5 2.5','not cut off, the whole body is drawn','nothing',f'right arm in the picture {O} (face of B2); left arm {F} (hangs)',NO,BR,'clear'),
head('B2','r2c1 2.0 3.0','not cut off, the whole body is drawn (legs and feet seen through a transparent cloth)','nothing',f'left arm in the picture {H} (large open ring, its ends at the edge of the blue field); right arm {F} (goes under the belt of the cloth to the own belly)','nearer end points away from the body, at own groin no',BR,'doubtful'),
head('B3','r2c2 5.0 3.0','not cut off, the whole body is drawn','nothing',f'left arm in the picture {F} (hangs in its own blue field); right arm {F} (stretched towards B4 without touching, falling lines reach the forearm)',NO,BR,'clear'),
head('B4','r2c2 6.5 3.5','not cut off, the whole body is drawn','nothing',f'right arm in the picture {F} (hangs, fingers close to the edge of its own field); other hand {F} (not visible)',NO,BR,'doubtful'),
head('C1','r2c1 2.0 8.0','knee',rim+' (bowl of a funnel-shaped vessel)',f'left arm in the picture {IN} (small green opening at the side of the vessel); right arm {H} (two round knobs and a small ring)','nearer end points away from the body, at own groin no',BR,'clear'),
head('D1','r2c2 6.5 7.5','knee','the surface of a coloured field the body stands in (blue in a cup-shaped vessel, lower part of the legs)',f'left arm in the picture {IN} (falling blue stream); right arm {F} (hangs)',NO,BR,'doubtful'),
'GROUPS: A (row on one ground line) heads 10-10, ankle 3, knee 2, hip 1, chest 1, not cut off 3, hands on or in something 2, breasts drawn 9, chest or groin shown and none of these drawn 1, doubtful for levels, clear for heads',
'B (one blue field, two at each end) heads 4-4, not cut off 4, hands on or in something 2-3, breasts drawn 4, clear for heads',
'C heads 1-1, knee 1, hands on or in something 2, breasts drawn 1, clear',
'D heads 1-1, knee 1, hands on or in something 1, breasts drawn 1, clear for the head',
'PAGE: heads counted from left and top 16, from right and bottom 16, clear','total 16-16']
NF='none of these, with at least one ankle or foot visible'
rows=[('Cs333','; '.join(a),'doubtful','Four heads twice; doubt only about cut levels, B1 breast and D1 hidden hand. Partial figures on neighbouring leaves at both sides left out.'),
('Cs003',NF+' || clear','clear','Only B1 has feet: toes beside the writing, no wound, tool or drops. Dots fall on its head. A1 and C1 end in tubes, D1 has a tail.'),
('Cs093','no figure sits on a seat, stool or bench || clear','clear','A1 and C1 stand in tube mouths, B1 lies in a wide tube mouth, D1 has a fish-shaped lower part in the green field.'),
('Cs437','writing on both sides of it in the same line','clear','Several groups stand left and right of the box.'),
('Cs101','A','clear','A is in the top line, B about halfway down.'),
('Cs457','; '.join(b),'doubtful','Sixteen heads twice; doubt about cut levels and some hands. C and D are nearly level, lettered from left to right.'),
('Cs449',NF+' || doubtful','doubtful','Feet at A2, A6, A9, A10, B1-B4. Blue channel starts at the ground line close behind the heel of A9, not on its skin.'),
('Cs507','no figure sits on a seat, stool or bench || clear','clear','A6 stands on or in a blue tub with both feet drawn; B2 wears a transparent cloth but no seat is drawn.'),
('Cs484','writing on both sides of it in the same line','clear','Several groups stand left and right of the box.'),
('Cs226','A','clear','A is in the first text line, B far below.')]
import os
os.makedirs('readers/counts',exist_ok=True)
with open('readers/counts/a-c16.tsv','w') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in rows: assert len(r[3].split())<=30,(r[0],len(r[3].split())); f.write('\t'.join(r)+'\n')
