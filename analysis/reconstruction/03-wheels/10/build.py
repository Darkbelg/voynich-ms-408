import csv
out=csv.writer(open('spans.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
boxes={}
for row in open('data'):
 p=row.split()
 if len(p)<5:
  if len(p)==4:n,panel=p[:2]
  k,kind=p[-2:]
  line=k+'-'+kind
  i=0
  continue
 i+=1
 gap=p.pop() if p[-1].isdigit() else ''
 a,b,c,d=map(int,p[:4])
 obs,_,alt=' '.join(p[4:]).partition('|')
 out.writerow([n,panel,'10',line,i,a,b,c,d,obs,alt,gap,'partial'])
 boxes.setdefault((n,panel,line),[]).append((a,b,c,d))
with open('notes.md','w') as f:
 f.write("""# Reader 10
Eight full TIFF surveys at 1/8 scale in numbered JPGs, then native crops in lettered JPGs. Red grid text added for navigation can cover flecks. Source windows in boxes (scan, crop, left top right bottom exclusive), TIFF paths below. Line envelopes below aggregate observed portions only. Native x increasing for top arcs and short runs, upper then lower for y-isolated. Either direction and any origin around rings remain possible. No counting units implied. Adjacent spans can overlap where projections cross. Gaps are estimated horizontal clearance from x1 to next x0 in table, ±5 pixels per edge, blank unmeasured. No clear writing-to-writing row join established. Tall paired forms could divide between stems or include adjacent low sweeps. Raised hooks could stand separately.

Each panel has one outer arc sample, one candidate high isolated group and a central darker sample. Height rankings approximate where several groups flank stars. 134 and 133 outer arc inside standing figures, 132 and 131 outside figures. On 130 the third wheel has figures above the sampled arc and feet reach it. Other three have writing above heads. 129 and 128 figures rise from containers under outer arc. 127 fold interrupts outer band, stacked short lines between containers and dark marks between fish. On 134 and 133 lower drawing contours complicate central traces. Peripheral numbers, lower corner marks, adjacent edge fragments and drawing strokes excluded. Partial throughout. Outside these 36 windows no systematic detail coverage, including all remaining circumference on each wheel, inner bands, other short groups and margins. Context crops show some of these. No claim to resolve faint traces.

""")
 import glob
 for n in range(134,126,-1):f.write(glob.glob('../../../../images/'+str(n)+'_*.tif')[0]+'\n\n')
 for key,bb in boxes.items():
  f.write(' '.join(key)+' '+str(tuple((min if j<2 else max)(v) for j,v in enumerate(zip(*bb))))+'\n\n')
print(len(boxes))
