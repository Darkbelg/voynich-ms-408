"""Measurements on numbered panels and detail crops before consulting any ink index.
Each outer row uses left and right extents (including obvious tails when visible)
and a representative low-body baseline. Sector 10 has a stained, uncertain right extent.
"""
from details import *
data=[
# rows (incl. candidate), top and bottom candidate, low body height, face x, y, top,
# inner line centre, independent confidence and comments
([(282,656,375),(310,632,460),(321,599,531),(367,473,635)],580,654,18,450,730,693,452,819,'possible caption',
'The fourth row is darker and shorter. Its centre falls 30 px left of the face and its left edge continues the inward step of the three rows above it. The extra space is modest. The row falls at the same height over the face as the isolated lines in 3 and 4. A paragraph ending remains plausible.',
'Low dark ring G87, two full shafts with free left tip and high right eye G3a, low pocket and short right leg G57. The last eye has a crossing and a faint tail down left with a gap in its course, favouring G54. No separate slant visible.'),
([(256,663,372),(286,637,463),(296,441,551)],506,582,20,449,729,686,457,805,'paragraph ending likely',
'The short third row keeps the previous pitch and approximately the paragraph left inset. It ends just left of the face centre with a broad gap to the face. Nothing else is visible in that gap apart from a dot farther right. The shortness alone might suggest a label.',
'First pocket curls into a long thin leftward tail like G75. Two offset loops G64 precede a pocket with a short slant G57. Last has a faint upper curl over a small arch, a leg on the right, and no strong long tail. G799 possible, boundaries unclear.'),
([(292,695,354),(318,657,428),(378,597,646)],583,689,20,477,728,694,465,801,'separate line likely',
'Nearly centred and set well below two close rows. There is a clear interval within this line and a long tail descends close to the face. The blue patch reaches the left side. The two parts may be separate units.',
'Low ring beside a tall right eye. Blue masks part of the upright below. One full stem clear, a second doubtful. A low pocket G57 leads to one free short slant and a returning bowl G9 with an apparently open tip. A gap near 26 px precedes a second G57 and a short low slant with upper eye and long descending return, close to G799.'),
([(282,579,344),(309,559,411),(354,551,637)],576,675,19,460,725,693,457,789,'separate line likely',
'Almost exactly centred over the face and filling much of the narrow space between the radial lines. The interval below row two is conspicuously larger than the first pitch. Writing continues close to the right rule.',
'Low ring under a long left reach of one high shaft. An upper right return crosses the shaft, like G7. A separate low pair shares a bar G2. A ring and a crossed eye with a fine diagonal below G54 follow. Next the lower part of a second high loop is heavy and unclear, possibly G64. The last low pocket descends near the sloping rule, which is farther right.'),
([(224,724,361),(255,666,441),(324,635,590)],526,608,20,452,710,665,448,794,'separate line likely',
'The longest isolated line. Its right half runs well past the face and its centre lies right of it. Two visibly separated parts, with nearly twice the ordinary pitch above. A full third row of the paragraph remains possible.',
'Low left ring touches the extended lower arm of a tall G7-like shape, one long shaft and high right eye. A pocket precedes an angled foot with high left hook G63. About 27 px of clear space leads to a ring, an open low cup, another ring, a crossed eye with diagonal G54, then two lobes G64. A pocket and a returning bowl close the row, no clear intervening free slant.'),
([(356,694,337),(368,699,417),(409,599,604)],539,641,19,526,721,690,521,795,'separate line likely',
'Centred a little left of the face, narrow relative to both outer rows. The interval after the second row is more than twice the first pitch. Leftward tail contributes to the displacement.',
'Left pocket with a long thin tail bending down left G75, two full stems, light upper left return and high right eye G3b, then a ring adjoining the right foot. A low pocket G57, two distinct short slants G8 and a returning bowl G9. Upper curve fades against the support.'),
([(312,682,331),(328,674,411),(351,654,493)],428,523,19,499,711,676,505,782,'no separate line',
'The third row is broad and centred, comparable in width after taper. It maintains the pitch above it, followed by uninterrupted blank space to the face.',
'Left long descent and tall double stem with two upper turns. The middle group has a low arch, two short strokes and a faint turned end. At right a low ring and a faint short pocket or tail. No independent dark strokes in the next row.'),
([(290,701,324),(294,702,398),(314,703,473)],432,533,18,461,707,665,467,789,'no separate line',
'The third row occupies nearly the entire remaining width. Regular pitch and a large blank interval down to the face. A rightmost tail curves below the line.',
'Upper and lower lobes at left, then a low arch and short slants under a faint return. A break and another arch with two short strokes. At right a pronounced descent close to the divider, hooked back at the bottom. This belongs at the outer row.'),
([(272,699,338),(311,692,418),(349,652,497),(392,510,635)],559,663,19,488,714,678,458,787,'probable separate line',
'The short line starts along the projected inset of the paragraph. This favours a final row. But the pitch increases, the midpoint falls only a little left of the face, and the low bodies sit close to the face as in 3, 4 and 11. The right rule is hard to follow.',
'Low pocket and long diagonal curving down left G75. A tall shaft has an open upturn at left, a right eye and lower sweep crossing the shaft G7. After a low arch G57 I see one free short slant and a rising outer bowl with a faint open tip G9.'),
([(269,583,324),(296,565,389),(316,559,454),(325,523,516)],471,531,18,452,721,687,463,797,'paragraph ending likely, stained',
'The fourth row begins at the expected pitch and left inset. Its extent under the brown patch is uncertain. A small isolated dark trace reaches down toward the face around x420 y627. Damage could obscure a further line but no continuous row is visible there.',
'Two offset lobes at left G64 and a lower arch G57. Adjacent uprights may be joined by a bar. A thin tilted line crosses the dark patch into the low bodies. Irregular dark points on the right and a short detached trace below do not resolve into a sequence.'),
([(161,574,358),(220,565,433),(285,498,643)],602,668,19,399,735,701,414,808,'separate line likely',
'The short row follows the slope of both upper rows but is much lower, centred within a few pixels of the face. Its right end is darker. This is the clearest example where tone changes within a row.',
'Two lobes G64 at left, then a faint low body and eye with descending oblique, possibly G54. A shared low bar ends before an angled dark foot. A high curl above this junction could join that foot as G63 or mark the preceding bar as G5. The next ring is dark. A low oval with a small detached high dash precedes a pocket with a fine tail down left G75.'),
([(178,655,348),(216,626,456),(242,609,535)],477,578,19,438,733,702,419,819,'no separate line',
'The last row stays broad with multiple parts across the sector. Its pitch is shorter than that of the upper pair. A large interval to the face contains a bluish patch to the left but no distinct stroke group.',
'At left a tall shaft, a high right loop and a crossing arm stand above low forms. A gap then a two-lobed mark, low arch and two short slants toward a thin return. Another two-lobed mark, a pocket and a small eye with a descending diagonal at right.')]
def save(name,cols,rows):
    with (D/(name+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)
if __name__=='__main__':
    a=[];b=[];c=[]
    for i,(par,top,bottom,body,x,y,face_top,inner_x,inner_y,judgment,reason,description) in enumerate(data,1):
        l,r,baseline=par[-1]
        m=round((l+r)/2)
        pitch=(par[-2][2]-par[0][2])/(len(par)-2)
        sep=baseline-par[-2][2]
        a.append([121,'f67r',i,phi(i)%360,*orig(i,x,y),*orig(i,m,baseline),*orig(i,inner_x,inner_y),len(par),l,r,top,bottom,baseline,body,x,y,face_top,round(pitch,1),sep,round(sep/pitch,2),m-x,y-baseline,face_top-bottom,judgment,reason,description])
        for j,(p,q,v) in enumerate(par,1):
            b.append([i,j,p,q,v,*orig(i,p,v),*orig(i,q,v)])
        c.append([i,*[z for p in [(l,top),(r,top),(r,bottom),(l,bottom)] for z in orig(i,*p)]])
    save('independent','scan folio sector clockwise face_x face_y candidate_x candidate_y inner_label_x inner_label_y nlines panel_l panel_r panel_top panel_bottom panel_baseline body_h_est panel_face_x panel_face_y panel_face_top earlier_pitch last_pitch ratio offset_from_face face_to_baseline ink_to_face verdict layout strokes',a)
    save('rows','sector row panel_l panel_r panel_baseline left_x left_y right_x right_y',b)
    save('corners','sector tl_x tl_y tr_x tr_y br_x br_y bl_x bl_y',c)
