fig=["F 12:00","S 1:00 joined by a drawn line to figure no. 2","F 1:30","S 2:00 joined by a drawn line to figure no. 3","F 2:30","S 3:30 joined by a drawn line to figure no. 4","F 4:00","S 5:00 joined by a drawn line to figure no. 5","F 5:00","S 6:00 joined by a drawn line to figure no. 6","F 6:30","S 7:30 joined by a drawn line to figure no. 7","F 7:30","S 8:30 joined by a drawn line to figure no. 8","F 9:00","S 10:00 joined by a drawn line to figure no. 9","F 10:00","F 11:00","S 11:30 joined by a drawn line to figure no. 10","S 12:00 touched or held by a hand of figure no. 1"]
k=0;o=[]
for i,x in enumerate(fig,1):
    if x[0]=="F": k+=1; x=f"F (figure no. {k})"+x[1:]
    o.append(f"{i}. {x}")
rows=[
("An033","open: the inside of the strip runs into the painted area with no line between","clear","The strip's two side lines each turn outward into the area's outline; the outline is interrupted between them and no line closes the mouth."),
("An021","; ".join(o)+"; figures 10-10, stars 10-10; total 20-20","doubtful","Counts are clear. Doubtful: the last star's ray ends a hair above figure 1's fingers; figure 9's hand is lost in the fold."),
("An035","yes, a closed outline lies between them","clear","The row sits inside the red jar; the jar's side, rim and base lie between it and the blocks above and below."),
("An030","yes: a drawn line or painted shape continues across the fold (say where) - left leaf tips of the blue plant in the upper half, and a green leaf at the bottom edge","clear","Outlines of two blue leaf tips cross the left crease; green paint and outline at the bottom lie on both sides of it."),
("An004","D","doubtful","Large green body with narrow drooping part lies mostly in D; its curled, scalloped lower end continues into E."),
]
open("readers/place/b-again-08.tsv","w").write("n\tanswer\tsure\tnote\n"+"".join("\t".join(r)+"\n" for r in rows))
for r in rows: print(r[0],len(r[3].split()))
