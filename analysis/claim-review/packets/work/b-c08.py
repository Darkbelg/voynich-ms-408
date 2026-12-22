import csv
H="hidden (arm runs to {} and no hand is drawn)"
F="the surface of a coloured field the body stands in"; O="another figure"; R="a drawn rim or wall in front of the body"
br="breasts drawn"; no="chest and groin both hidden or cut off"
A=[("r2c1 3.5 3.1","knee",F,"free, hanging in its own pool",H.format("the shoulder of A2"),br,"clear"),
("r2c1 5.0 3.1","knee",F,"free, beside its own hip",H.format("the shoulder of A3"),br,"clear"),
("r2c1 6.1 3.2","knee",F,"free, beside its own hip",H.format("the shoulder of A4"),br+" (faint scribble at the groin)","clear"),
("r2c1 7.4 3.4","knee",F,"free, in its own pool, partly under green",H.format("the shoulder of A5"),br,"clear"),
("r2c1 8.65 3.6","knee",F,"free, in its own pool","free, beside its own waist",br,"clear"),
("r2c1 9.55 3.8","knee",F,H.format("the shoulder of A5"),"on its own hip",br,"clear"),
("r2c2 1.95 3.9","knee",F,H.format("the shoulder of A6"),"on its own hip",br,"clear"),
("r2c2 3.0 3.9","knee",F,H.format("the shoulder of A7"),"on its own hip",br,"clear"),
("r2c2 3.9 4.1","knee",F,H.format("the shoulder of A8"),"hidden behind its own hip",br,"clear"),
("r2c2 5.25 4.2","knee",F,H.format("the shoulder of A9"),"free, hanging in its own pool",br,"doubtful for the level: hip or knee")]
B=[("r3c1 4.5 5.05","chest",R,"hidden","hidden",no+" (only the upper chest shows)","clear"),
("r3c1 5.05 5.15","chest",R,"hidden","hidden",no+" (only the upper chest shows)","clear"),
("r3c1 5.15 3.9","hip",F,"free, in its own pool","free, in front of its own hip or the lap of B5",br,"clear; level doubtful"),
("r3c1 5.8 5.25","neck",R,"hidden","hidden",no,"doubtful for the level: neck or chest"),
("r3c1 5.95 3.85","hip",F,H.format("the arm of B3"),"hidden behind B6",br,"clear; level doubtful"),
("r3c1 6.45 4.4","hip",F,"holding a loose object, doubtful: fingers on a small dotted oval behind the hair of B4","free, beside the hair of B9, may touch it",br,"clear; hands doubtful"),
("r3c1 6.9 3.65","hip",O+" (B6)",H.format("the head of B6"),H.format("the hair of B10"),br,"clear"),
("r3c1 7.25 5.5","knee",F,"on its own hip","free, raised with open fingers",br,"clear; level doubtful"),
("r3c1 7.35 4.95","neck",O+" (arm of B12 and B8)","hidden","hidden",no,"part; clear; level doubtful"),
("r3c1 7.65 4.15","hip",O+" (B9 and arm of B12)",H.format("the head of B9"),H.format("the head of B12"),br,"part; clear"),
("r3c1 8.1 3.5","hip",O+" (B14, B10, B12)",H.format("the head of B10"),"hidden behind B14",br,"part; clear"),
("r3c1 8.2 4.8","chest",O+" (B13)","free, hanging over the water above B8","hidden behind B13",no,"part; clear"),
("r3c1 8.2 5.4","hip",F,"hidden (forearm fades, no hand drawn)","on its own hip",br,"clear; level doubtful"),
("r3c1 8.35 4.15","hip",O+" (B12 and B15)","hidden","hidden behind B15",br+" (outline only, doubtful)","part; clear; sex doubtful"),
("r3c1 8.9 4.75","hip",O+" (B13)",H.format("B12 and B13"),"hidden behind B17",br,"part; clear; level doubtful"),
("r3c1 9.2 3.75","hip",F,H.format("the shoulder of B14"),"on the rim or outer edge of an enclosure, doubtful: arm over the pool wall, hand bent down on its inner face",br,"clear; right hand doubtful"),
("r3c1 9.35 5.45","hip",F,"free, in its own pool","on its own hip",br,"clear"),
("r3c2 1.4 5.0","ankle",O+" (B17)",H.format("the hair of B17"),"on its own hip",br,"clear; level doubtful: leg narrows behind the arm of B17"),
("r3c2 2.3 5.7","knee",R,"free, in its own pool","on the rim or outer edge of its enclosure",br,"clear; level doubtful")]
def t(L,X):
    out=[]
    for i,(p,lv,by,h1,h2,s,c) in enumerate(X,1):
        obj="nearer end away from the body, held at own groin no, doubtful" if 'loose object' in h1 else "none"
        out.append(f"{L}{i} {p}: (a) {lv}, (b) {by}, (c) hand at picture left {h1}, hand at picture right {h2}, (d) {obj}, (e) {s} [{c}]")
    return out
from collections import Counter
print(Counter(x[1] for x in B),Counter(x[5][:12] for x in B),len(A),len(B))
S=["GROUP A (row in the upper green pool): heads low 10 high 10, knee 10, other levels 0, hands on or in something low 0 high 9 (9 arms reach a neighbour but show no hand), breasts drawn 10, beard or male genitals 0, shown without marks 0, hidden or cut off 0 [clear]",
"GROUP B (lower blue pool, numbered by place from left to right): heads low 19 high 19, ankle 1, knee 2, hip 11, waist 0, chest 3, neck 2, not cut off 0, hands on or in something low 1 high 13 (sure: B19 on the rim, doubtful: B16 on the rim, B6 on an oval, arms that end at a neighbour), breasts drawn 14 (B14 doubtful), beard or male genitals 0, shown without marks 0, hidden or cut off 5 [heads clear, levels doubtful]",
"PAGE heads total 29-29 [clear]"]
rec="; ".join(t("A",A)+t("B",B)+S)
# bands in original pixels
bx=[(570,1290,1500),(765,1300,1500),(975,1370,1520),(1195,1410,1560),(1410,1440,1590),(1515,1450,1620),(1640,1480,1650),(1790,1490,1650),(1955,1550,1670),(2130,1560,1700)]
bands="; ".join(f"{i}. band at x {x}, y {a}-{b} of the photograph, reaches head {i} from the left (A{i}): yes [clear]" for i,(x,a,b) in enumerate(bx,1))+"; total 10-10"
px=[(675,1390),(875,1445),(1085,1470),(1305,1490),(1470,1530),(1575,1520),(1720,1560),(1885,1570),(2045,1590),(2230,1610)]
pat="; ".join(f"{i}. patch at x {x}, y {y} of the photograph, 2 rows, "+(f"between two bands ({i} and {i+1})" if i<10 else "right of the last band")+" [clear]" for i,(x,y) in enumerate(px,1))+"; total 10-10"
both="writing on both sides of it in the same line"
rows=[("Cs294",rec,"doubtful","Heads counted twice, right to left then left to right: 10 and 19 each time. Levels, and hands in the crowded lower pool, are the doubtful part."),
("Cs149","no ankle or foot is visible on this page","doubtful","Legs of both groups fade in green or blue or end behind figures. B18's lower leg narrows behind B17's arm; no sure ankle or foot. No cut, blade or drops."),
("Cs487","no figure sits on a seat, stool or bench","clear","All 29 stand or sit in the two pools; no seat is drawn."),
("Cs252",bands,"clear","Ten wavy bands, one to each head. The scaly tail at the right end of the large shape stops at band 10 and is not counted."),
("Cs322",pat,"clear","Long text lines above the shape and below the pool are not counted."),
("Cs498","a patch touches a band without any pointer","doubtful","Patch 6, lower row: the thin tail of its first mark runs to the right edge of band 6. No separate pointer at any patch."),
("Cs359",both,"clear","Ink runs stand left and right of the box in the same row."),
("Cs116","A","clear","A stands in the first row of the page, B below the upper pool."),
("Cs109",both,"clear","Ink runs stand left and right of the box in the same row."),
("Cs042","B","clear","B stands in the second row of the page, A below the upper pool."),
("Cs423","into a half and two quarters, the lines meeting like a T","clear","One level line across; one upright line from its middle to the top edge only."),
("Cs013","(a) at the bottom || (b) writing in every part","clear","Lower half undivided with three rows; each upper quarter has one short run."),
("Cs072",both,"clear","Ink runs stand left and right of the box in the same row.")]
import os; os.makedirs('readers/counts',exist_ok=True)
with open('readers/counts/b-c08.tsv','w') as f:
    f.write('n\tanswer\tsure\tnote\n')
    for r in rows:
        assert len(r[3].split())<=30,(r[0],len(r[3].split())); assert not any('\t' in c or '\n' in c for c in r)
        f.write('\t'.join(r)+'\n')
