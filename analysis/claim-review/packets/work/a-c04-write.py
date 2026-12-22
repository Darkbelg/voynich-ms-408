h=lambda v:f'{round(v/156*2)/2:.1f}'
T='in or touching its hand'
F=[(0,'11:30','r1c1',745,395),(0,'12:00','r1c1',1070,375),(0,'12:30','r1c2',625,345),(0,'12:30','r1c2',865,450),
(1,'12:00','r1c2',375,770),(1,'1:00','r1c2',745,870),(1,'1:30','r1c2',985,1010),(1,'2:00','r1c2',1210,1325),(1,'3:00','r2c2',1260,370),(1,'4:00','r2c2',1205,760),(1,'4:30','r2c2',950,1060),(1,'5:30','r2c2',605,1245),(1,'6:30','r2c1',1035,1265),(1,'7:00','r2c1',680,1110),(1,'7:30','r2c1',495,920),(1,'8:30','r2c1',320,565),(1,'9:30','r1c1',310,1465),(1,'10:00','r1c1',450,1195),(1,'11:00','r1c1',680,940),(1,'11:30','r1c1',895,795),
(2,'12:30','r1c2',530,1210),(2,'2:00','r1c2',795,1430),(2,'3:30','r2c2',840,540),(2,'5:00','r2c2',615,810),(2,'6:00','r2c1',1105,860),(2,'7:30','r2c1',850,740),(2,'8:30','r2c1',710,455),(2,'9:30','r2c1',705,265),(2,'10:00','r1c1',790,1405),(2,'11:30','r1c1',1015,1215)]
P=[]
for i,(b,c,t,x,y) in enumerate(F,1):
    s,w,k=T,'one','clear'
    if i==12: s,k=T+' (hand at the tip of a ray)','doubtful'
    if i==22: w,k='one (a wide space inside it, could be two: second below the first)','doubtful'
    if i==24: s,k='joined to the figure by a drawn line (yellow stroke up to the chest or arm; small star)','doubtful'
    P.append(f'{i}, band {b}, {c}, {t} {h(x)} {h(y)}, star {s}, writing {w}, {k}')
A={}
A['Cs192']=('Part 1 (number, band, clock, tile and place of head, star, writing, flag): '+'; '.join(P)+' || Part 2: 1, centre, 12:00, r2c1 '+h(1185)+' '+h(245)+', distance 2.5 tenths, circle line between yes, joined to an animal at the centre, larger, short group of writing beside it no, clear; no other star outside part 1 || Part 3: figures band 0 low 4 high 4; band 1 low 16 high 16; band 2 low 10 high 10; wheel low 30 high 30; stars band 0 low 4 high 4; band 1 low 16 high 16; band 2 low 10 high 10; centre low 1 high 1; clear; total 30-30','clear','Clockwise and anticlockwise agree. Every figure has its own star. No partial figures.')
A['Cs141']=('animals: 1; human figures: 0; lifeless objects: 0 apart from one star-shaped mark (1 if the star is counted) || clear','clear','One green four-legged animal; a star above, joined to its mouth by a line; a short dark group of writing under the feet.')
A['Cs074']=('one animal: (a) 4; (b) plain feet, paws or hooves; (c) none; (d) curled or looped; (e) plain; (f) no; (g) a line that ends at a star-shaped mark; (h) only one animal || clear','clear','One foreleg raised, with toes. One upright point on the head looks like an ear. Tail loops, its thin end hangs behind. Small marks along the belly edge.')
A['Cs196']=('no human figure; (c) no object (only the star-shaped mark on a line to the animal) || clear','clear','Only the animal, the star and writing lie inside the innermost ring.')
A['Cs460']=('no such gap || clear','clear','Head to head: band 1 about 17-26 degrees, band 2 about 21-48. Band 0 is only a short row at the top; the rest outside the circle is empty.')
A['Cs079']=('band 0 darker or heavier || doubtful','doubtful','Same yellow-brown colour, but body outlines in band 0 are somewhat fuller; band 1 finer. Dark touches on hair and breasts occur in both.')
A['Cs053']=('they stand in clear space and the writing keeps clear of them || doubtful','doubtful','Feet end on the faint, broken outermost line, above the writing. Only one foot of the third figure meets the top of a written sign.')
A['Cs114']=('the same size, within a quarter || clear','clear','Head to foot about 325-385 pixels in band 0, about 320-345 in band 1.')
A['Cs307']=('the same, within a quarter || doubtful','doubtful','Head to head on average about 315 pixels in band 0 and 300 in band 1; single gaps vary in both, the last pair of band 0 is closest.')
A['Cs483']=('one group at every place || clear','clear','Sixteen places, sixteen groups, each in the space after the figure going clockwise.')
A['Cs314']=('no split into halves || clear','clear','No line across, no dress or colour change. Small breaks in the circle lines near 12 and 6 look like faint pen or wear, not marks.')
A['Cs095']=('at the mouth or head of an animal at the centre || clear','clear','Leaves the lower left ray, curves left and down, ends at the lower jaw. Tiny breaks on the way.')
A['Cs280']=('clearly larger || doubtful','doubtful','About 165 pixels across against mostly 115-150 in the bands; outline also heavier.')
A['Cs331']=('A','clear','-')
A['Cs505']=('B','clear','-')
A['Cs272']=('A','clear','-')
A['Cs020']=('outside the box','clear','Point lies far to the upper right of the box.')
O='Cs192 Cs141 Cs074 Cs196 Cs460 Cs079 Cs053 Cs114 Cs307 Cs483 Cs314 Cs095 Cs280 Cs331 Cs505 Cs272 Cs020'.split()
with open('readers/counts/a-c04.tsv','x') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for n in O:
        assert len(A[n][2].split())<=30,(n,len(A[n][2].split()))
        f.write('\t'.join((n,)+A[n])+'\n')
