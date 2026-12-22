import csv
out=csv.writer(open('spans3.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
boxes={}
for row in open('data3'):
 p=row.split()
 if len(p)<5:
  if len(p)==4:n,panel=p[:2]
  k,kind=p[-2:]
  line='b3'+k+'-'+kind
  i=0
  continue
 i+=1
 gap=p.pop() if p[-1].isdigit() else ''
 a,b,c,d=map(int,p[:4])
 obs,_,alt=' '.join(p[4:]).partition('|')
 out.writerow([n,panel,'10',line,i,a,b,c,d,obs,alt,gap,'partial'])
 boxes.setdefault((n,panel,line),[]).append((a,b,c,d))
with open('notes3.md','w') as f:
 f.write("""# Right bends
Same sources and full numbered context views as notes.md. Native windows listed in boxes3 as scan, crop ID, left top right bottom exclusive. JPG names match the three letters after b3. Line boxes below aggregate observed portions. Inspect top to bottom (+y), following the turn right then left on the sheet. No preferred starting point or traversal implied. Gaps estimate clear rows from y1 inclusive to next y0 exclusive by native grid, ±5 pixels per edge. Blank where unmeasured. Overlapping projections are possible, especially with outward loops. Red grid labels are modern and can hide tiny marks.

134 and 133 sampled inside outer bodies and outside the inner pictures. On 132 the hole lies farther inward in ccc. The outer band runs very close to the right edge in cca, with a transverse smudge and no definite loss to clipping. Both 131 bends clear of main fold. On 130 the left two samples use the band outside the central animal and surrounding figures, third uses inner side of fold and fourth follows band right of brown vertical crease. On 129 the horn obscures possible contacts. On 128 and 127 containers approach the band but no certain row crossover. No previous span repeated. One bend and one nearby short group per panel, leaving the rest of each side beyond these boxes, almost all left turns and other neighbouring groups for further study. Fine spots, pale extensions and any extra writing beneath drawing strokes unresolved.

""")
 for key,bb in boxes.items():
  f.write(' '.join(key)+' '+str(tuple((min if j<2 else max)(v) for j,v in enumerate(zip(*bb))))+'\n\n')
print(len(boxes))
