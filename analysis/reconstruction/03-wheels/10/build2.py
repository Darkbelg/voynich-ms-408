import csv
out=csv.writer(open('spans2.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
boxes={}
for row in open('data2'):
 p=row.split()
 if len(p)<5:
  if len(p)==4:n,panel=p[:2]
  k,kind=p[-2:]
  line='b2'+k+'-'+kind
  i=0
  continue
 i+=1
 gap=p.pop() if p[-1].isdigit() else ''
 a,b,c,d=map(int,p[:4])
 obs,_,alt=' '.join(p[4:]).partition('|')
 out.writerow([n,panel,'10',line,i,a,b,c,d,obs,alt,gap,'partial'])
 boxes.setdefault((n,panel,line),[]).append((a,b,c,d))
with open('notes2.md','w') as f:
 f.write("""# Second sample
Same sources and numbered overviews as notes.md. See boxes2 for native windows (scan, crop ID, x0 y0 x1 y1 exclusive) and lettered JPGs. Below each b2 ID begins with its crop ID after the prefix. All boxes native, approximate, top left origin. Follow increasing x even on bottom turns, without inference of direction or beginnings. Recorded gaps estimate horizontal empty columns from x1 inclusive to following x0 exclusive, ±5 pixels each edge by visual grid. Blank means unmeasured.

The central dark groups were sampled before. Here short groups are immediately outside them, generally above among figures or next to stars. 134 and 133 small groups between torsos, 132 pale slants beside legs. On 131 both continuous inner arcs and adjacent isolated groups included. db and dc show intervening bands above dd. 130 left two short groups rise steeply toward upper right, third between hands, fourth alongside standing figure. 129 short curve above horns, 128 beside container, 127 beside star across fold. Bottom samples all curved with strokes extending down. Low loops may attach to neighbouring sweeps, pale marks may belong to outlines or surface. No clear join across rows. Sampling does not exhaust other groups or circumference. Each panel retains all but one lower sector and the selected inner groups in this pass. Red context labels may mask small marks.

""")
 for key,bb in boxes.items():
  f.write(' '.join(key)+' '+str(tuple((min if j<2 else max)(v) for j,v in enumerate(zip(*bb))))+'\n\n')
print(len(boxes))
