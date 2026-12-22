import csv
t=csv.writer(open('spans3.tsv','w'),delimiter='\t')
t.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
n=open('notes3.md','w')
print("""# Reader 07
Batch three. Native TIFF coordinates, top left zero, exclusive far edges. PNG names scan-x-y locate upper left. Overview JPEGs from pass one. Each run listed with envelope and geometry. Order increasing x unless indicated, no implied reading orientation or start. Numeric gaps are clear native columns (rows on descending arcs) estimated visually from last ink boundary x1 to next x0, or y1 to next y0 increasing y for downward runs, ±4 px at either edge. Blank unmeasured. All unlisted areas outside this sample, including adjoining circuits and rays.
""",file=n)
for l in open('data3'):
 if l.startswith('#'):print('\n'+l,file=n);continue
 if l.startswith('@'):
  s,p,a,d=l[1:].split(maxsplit=3);i=0;B=[];continue
 b,o,*z=l.strip().split('|');x,y,r,h=map(int,b.split());i+=1
 t.writerow([s,p,'07',a,i,x,y,r,h,o,*((z+['',''])[:2]),'partial'])
 B.append((x,y,r,h))
 if l.startswith(' '):
  print('-',p,a,*(f(c) for f,c in zip([min,min,max,max],zip(*B))),d.strip(),file=n)
