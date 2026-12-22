own='free, on its own body, or hidden'; oth='on another figure'; rim='on the rim or outer edge of a vessel, tube mouth or enclosure'; ins='inside a vessel, a tube mouth, falling lines or an enclosure other than its own'
br='breasts drawn'
def line(g,pos,a,b,l,r,e,fl,extra=''):
    return f"{g}: {pos}{extra}; (a) {a}; (b) {b}; (c) left-hand arm in picture: {l}, right-hand arm in picture: {r}; (d) no loose object; (e) {e}; {fl}"
kn='knee (thighs drawn, lower legs not drawn; hip is the other possibility)'; sf='the surface of a coloured field the body stands in'
A=[
line('A1','r2c1 7.5 3.0',kn,sf,ins+' (falling lines at the tube mouth)',own+' (hangs to own hip)',br,'doubtful for (a), rest clear'),
line('A2','r2c1 8.5 3.0',kn,sf,oth+' (reaches shoulder of A1)',own+' (own thigh)',br,'doubtful for (a), rest clear'),
line('A3','r2c2 1.5 3.0',kn,sf,oth+' (reaches shoulder of A2)',own+' (behind own hip)',br,'doubtful for (a), rest clear'),
line('A4','r2c2 3.0 3.5',kn,sf,own+' (hangs free)',own+' (at own hip, touching the outline of A5)',br,'doubtful for (a) and for the second hand'),
line('A5','r2c2 4.0 3.5',kn,sf,oth+' (reaches shoulder of A4)',own+' (ends between own hip and lap of A6, fingers not drawn)',br,'doubtful for (a) and for the second hand'),
line('A6','r2c2 5.0 3.5',kn,sf,oth+' (reaches shoulder of A5)',own+' (at own hip)',br,'doubtful for (a), rest clear'),
line('A7','r2c2 6.0 3.5',kn,sf,oth+' (reaches shoulder of A6)',own+' (behind own hip)',br,'doubtful for (a), rest clear'),
line('A8','r2c2 7.0 3.5',kn,sf,oth+' (passes behind arm of A7, hand at waist of A7)',own+' (at own hip)',br,'doubtful for (a), rest clear'),
line('A9','r2c2 8.0 3.0',kn,sf,oth+' (reaches shoulder of A8)',own+' (behind own back, hand not drawn)',br,'doubtful for (a), rest clear'),
"Group A summary: heads low 9 high 9; levels: knee 9 (doubtful, hip possible), all others 0; hands on or in something 8-10 (7 on another figure, 1 in falling lines, 2 more open at A4 and A5); breasts drawn 9, beard or male genitals 0, none drawn 0, hidden 0; clear for heads and (e), doubtful for levels and hands",
"Page: left to right 9, right to left 9; total 9-9"]
w='not cut off, the whole body is drawn'; n='nothing'
B=[
line('A1','r1c1 2.0 2.0',w,n,ins+' (fingers in the scalloped mouth below the falling lines)',rim+' (raised to the lower end of the wavy edge)',br,'clear, second hand doubtful'),
line('B1','r1c1 2.5 6.5',w,n,ins+' (fingers in the tube mouth)',own+' (own hip)',br,'clear'),
line('C1','r2c1 1.0 2.5',w,n,own+' (behind the back)',oth+' (arm crosses the falling lines, hand on forearm of D1)',br,'clear, second hand doubtful'),
line('D1','r2c1 2.5 2.5',w,n,oth+' (closes on wrist of C1, inside the falling lines)',own+' (own hip)',br,'clear, first hand doubtful'),
line('E1','r2c1 1.5 5.5',w,n,own+' (held out behind, free)',own+' (hangs behind the hair)',br,'clear, second hand doubtful'),
line('E2','r2c1 2.5 6.0',w,n,own+' (arm not drawn)',own+' (own hip)',br,'clear'),
line('F1','r3c1 2.5 5.5',w+' (legs under green paint, one foot faint, toes not visible; ankle possible)',n,rim+' (on the outside of the cross tube)',rim+' (forearm crosses the belly, hand in front of the cross tube)','chest or groin shown and none of these drawn','doubtful'),
"Group summaries: A heads 1-1, not cut off 1, hands on or in something 2, breasts drawn 1; B heads 1-1, not cut off 1, hands 1, breasts drawn 1; C heads 1-1, not cut off 1, hands 1, breasts drawn 1; D heads 1-1, not cut off 1, hands 1, breasts drawn 1; E heads 2-2, not cut off 2, hands 0, breasts drawn 2; F heads 1-1, not cut off 1 (or ankle 1), hands 0-2, chest or groin shown and none drawn 1 (doubtful); all other levels and classes 0; clear except F",
"Page: top to bottom 7, bottom to top 7; hands on or in something 5-7; breasts drawn 6-7; total 7-7"]
R=[
('Cs408','; '.join(A),'doubtful','Nine heads in one green pool, clear. Legs fade into green below the thighs. Limbs on neighbouring leaves and the facing page left out.'),
('Cs222','no ankle or foot is visible on this page','clear','All nine bodies end in the green field above the ankle. A foot at the left edge belongs to another leaf.'),
('Cs238','no figure sits on a seat, stool or bench','clear','All nine are in the green pool; no seat is drawn.'),
('Cs284','writing only to its left: it ends its line','clear','Bare margin to the right, several groups to the left.'),
('Cs513','A','clear','A is in the top line, B far lower at the left margin.'),
('Cs215','; '.join(B),'doubtful','Seven heads, clear. Doubt only for F1 and some hands. C1 and D1 stand in separate cups. Face at upper right belongs to another leaf, left out.'),
('Cs089','none of these, with at least one ankle or foot visible','clear','Feet visible on A1, B1, C1, D1, E1, E2; F1 faint. Feet touch a shaft or rims; no cut, tool or drops start there.'),
('Cs039','no figure sits on a seat, stool or bench','doubtful','F1 has bent legs before a horizontal tube with short paired strokes, but the tube passes behind the waist, not under the body.'),
('Cs118','writing only to its right: it begins its line','clear','First group at the left margin; only the drawing lies to its left.'),
('Cs440','A','clear','A is in the top line, B about halfway down the text.')]
with open('readers/counts/a-c15.tsv','w') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in R:
        assert len(r[3].split())<=30,(r[0],len(r[3].split())); f.write('\t'.join(r)+'\n')
