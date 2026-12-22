def h(x):
    x=x%12 or 12
    return f"{int(x) if x>=1 else 12}:{'30' if x%1 else '00'}"
def ring(items,tot):
    # items: ('F',clock) or ('S',clock,rel,fig)
    out=[];f=s=0
    for it in items:
        if it[0]=='F': f+=1; out.append(f"F{f} {h(it[1])}")
        else:
            s+=1; r={'L':f"joined by a drawn line to figure no. {it[3] if len(it)>3 else 0}",'H':f"touched or held by a hand of figure no. {it[3] if len(it)>3 else 0}",'0':"standing free"}[it[2]]
            out.append(f"S{s} {h(it[1])} {r}")
    return "; ".join(f"{i}. {o}" for i,o in enumerate(out,1))+f"; total figures {tot[0]}; total stars {tot[1]}"
r130=ring([('S',0,'H',9),('F',.5),('S',1,'H',1),('F',2),('S',2.5,'L',2),('F',3.5),('S',4,'H',3),('F',5),('S',6,'H',4),('F',6.5),('S',6.5,'H',5),('F',7.5),('S',7.5,'H',6),('F',8.5),('S',9,'L',7),('F',10.5),('S',11,'L',8),('F',11.5)],('9-9','9-9'))
r127=ring([('F',0),('S',1,'L',2),('F',1.5),('S',2,'L',3),('F',2.5),('S',3.5,'L',4),('F',4),('S',5,'L',5),('F',5),('S',6,'L',6),('F',6.5),('S',7.5,'L',7),('F',7.5),('S',8.5,'L',8),('F',9),('S',10,'L',9),('F',10),('F',11),('S',11.5,'L',10),('S',12,'0')],('10-10','10-10'))
fc=[0,.5,1,1.5,2,2.5,3.5,4,5,5.5,6.5,7,8,8.5,9.5,10,10.5,11,11.5]
sc=[0,.5,1,1.5,2,3,3.5,4.5,5,5.5,6.5,7.5,8,9,9.5,10.5,11,11.5,12]
o=[]
for i,(a,b) in enumerate(zip(fc,sc),1): o+=[('F',a),('S',b,'L',i)]
r2=ring(o,('19-19','19-19'))
R=[
('P2029','on two separate bodies','clear','Two root bodies with their own outlines; one arm of the right root only crosses over an arm of the left root.'),
('P2074','point C','clear','C lies clearly below A; B and D are in the upper row.'),
('P2007','the mouth or head of one of the two animals in the centre','clear','A thin line leaves the lower rays, bends left and down and ends at the snout tip of the upper animal.'),
('P2052','1. stops short, ends in the gap between two raised hands; 2. reaches a hand (raised hand of the figure to its right); 3. reaches a hand (raised hand below its left edge); 4. reaches a hand (upright hand just below it); 5. reaches a hand and goes on to the painted area; 6. reaches a hand and the painted area; 7. reaches a hand, with strokes going on below it to the painted area; total 7-7','clear','Seven wavy-edged bands, one below each scaly point. Bands 3 and 4 end right at the hands, not in the paint.'),
('P2097',r130,'clear','Figure no. = F number; clock taken at heads. S1 also touches the head of F1. S8 and S9 have a short line to the hand.'),
('P2030','yes: a drawn line or painted shape continues across the fold (say where): the tips of the two left arms of the blue plant in the upper half cross it, and the green leaf at the bottom edge of the view crosses it','clear','Crease lies at the left edge of the brown strip. A ray of the dark star flower, upper left, also just crosses it.'),
('P2075','1. left A, right B; 2. left B, right C; 3. left C, right D; 4. left D, right E; 5. left E, right none; total 5-5','clear','One run to the right of each figure; the first stands beside the damaged strip between A and B.'),
('P2008','one strip ends at or near point A and another begins there','clear','Upper strip widens and ends in a blunt tip just below A; a narrower strip starts at its left edge and runs down to B.'),
('P2053','1. outside, left of band 1, main row; 2. space 1, main row; 3. space 1, main row; 4. space 2, main row; 5. space 2, main row; 6. space 3, main row; 7. space 3, main row; 8. space 4, main row; 9. space 4, main row; 10. space 5, main row; 11. space 6, main row; 12. outside, right of band 7, main row; total 12-12','clear','Seven bands leave six spaces. No separate lower group in this view.'),
('P2098','wholly inside box G','clear','Box N is on the second line of the block, well within all four sides of G.'),
('P2031','outside the outline','clear','Box M is in the text block high above the drawing in B, on bare parchment.'),
('P2076','both edges stop against the outline they meet','clear','Both edges end at the lower outline of the green leaf; that outline runs on unbroken and nothing continues inside.'),
('P2009','all fall','clear','Two strips come from the left edge; both go down to the right until they meet the long vertical strip.'),
('P2054',r127,'doubtful','F and S numbered separately; figure no. = F number. Last star: raised hand of F1 ends just short of it. Lines at the fold (S6, S8) are faint.'),
('P2099','1. upper row: begins at a hand, it curves down and ends on this sheet before the edge; 2. lower row: begins at a hand, it curves down and ends on this sheet before the edge; 3. short third row under these: begins at a hand, it fades out before the edge; 4. upper loose rows at the right: begin at another drawn object (the dotted arc), it runs to the edge of the sheet or the fold and is cut off there; 5. lower loose row at the right: begins at another drawn object (the dotted arc), it runs to the edge of the sheet or the fold and is cut off there; 6. short row of about four dashes lower down: begins at the edge of the sheet (fold), it curves down and ends on this sheet','doubtful','Rows start as dots and three dashes at the hand; near the fold the dots split downward and toward the fold, so separate rows there are uncertain.'),
('P2032',r2,'clear','F and S numbered separately; figure no. = F number. Each star has a thin line to the arm, shoulder or tub rim of its figure.'),
]
with open('readers/place/b-place2-05.tsv','w') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in R:
        assert len(r[3].split())<=30,(r[0],len(r[3].split()))
        f.write('\t'.join(r)+'\n')
