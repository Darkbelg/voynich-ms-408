import csv
out=csv.writer(open('spans4.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
boxes={}
for row in open('data4'):
 p=row.split()
 if len(p)<5:
  if len(p)==4:n,panel=p[:2]
  k,kind=p[-2:]
  line='b4'+k+'-'+kind
  i=0
  continue
 i+=1
 gap=p.pop() if p[-1].isdigit() else ''
 a,b,c,d=map(int,p[:4])
 obs,_,alt=' '.join(p[4:]).partition('|')
 out.writerow([n,panel,'10',line,i,a,b,c,d,obs,alt,gap,'partial'])
 boxes.setdefault((n,panel,line),[]).append((a,b,c,d))
with open('notes4.md','w') as f:
 f.write("""# Additional right bends and short groups
Same numbered context views and native originals as notes.md. Panel names from navigation.csv. New JPGs named for two characters after b4, with source windows in boxes4 (scan crop left top right bottom, exclusive). Observed run envelopes below. Inspect toward increasing y only as a spatial convention. Clear gap estimates use y1 inclusive to next y0 exclusive, ±5 pixels per edge from grid, blank where uncertain. Shared heights do not establish contact.

132 72v1 inner bend interrupted by opening around y1510–1760. Shadow and underlying surface excluded. The portion below it is kept separate. Outer bend y1336–2077 already b3cca-bend, no clear intervening marks above that start from y1300. Added lower turn, extending left and down beyond guides to retain bends.
131 72v3 upper short already b3ddd-short near 2860,1590. Lower faint curl may belong to outline. Shapes farther down after the break excluded.
130 72r3 outer y1145–1824 already b3iii-bend. Faint earlier extension near crease included here. Inner starts slightly above y1050 and follows turn to y1826. Short by 7700,1450 already b3iii-short. 71v group near 2190,1340 already b3fff-short. 72r2 group near 5810,1530 already b3hhh-short. 128 70v1 near 2150,1770 already b3kkk-short. Each remaining point has a new short sample. No additional sectors surveyed. Fine marks along folds and drawing contacts remain unresolved.

""")
 for key,bb in boxes.items():
  f.write(' '.join(key)+' '+str(tuple((min if j<2 else max)(v) for j,v in enumerate(zip(*bb))))+'\n\n')
print(len(boxes))
