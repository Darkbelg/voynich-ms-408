import csv
t=csv.writer(open('spans.tsv','w'),delimiter='\t')
t.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
n=open('notes.md','w')
print("""# Reader 07
Native TIFF coordinates, exclusive far edges. JPEG contexts at 1/6 rounded down, PNG names scan-x-y give native crop origins. Below each sampled line box encloses the successive observations. Increasing x unless down or otherwise specified. Arc order follows local curvature, neither direction nor starting point established. Numeric gaps are approximate clear projections from preceding box end to next box start along sampling axis, ±5 px per edge for diffuse ink. Blank means unmeasured. No clear interline joins in samples unless discussed. Coverage limited to listed portions, all other ink context only, including continuation beyond boxes. Short samples within rings may have further neighbours.
""",file=n)
for l in open('data'):
 if l.startswith('#'):print('\n'+l,file=n);continue
 if l.startswith('@'):
  s,p,a,d=l[1:].split(maxsplit=3);i=0;B=[];continue
 b,o,*z=l.strip().split('|');x,y,r,h=map(int,b.split());i+=1
 t.writerow([s,p,'07',a,i,x,y,r,h,o,*((z+['',''])[:2]),'partial'])
 B.append((x,y,r,h))
 if l.startswith(' '):
  print('-',p,a,*(f(c) for f,c in zip([min,min,max,max],zip(*B))),d.strip(),file=n)
