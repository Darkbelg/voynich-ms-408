import csv
t=csv.writer(open('A.tsv','w'),delimiter='\t')
t.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
n=open('A.md','w')
print("""# Supplement 01, A, reader 07
Native TIFF coordinates, zero origin upper left, exclusive far edges. PNG filenames scan-x-y, no rescaling. Left to right inspection only, no assumed start. Run envelopes below and individual endpoints in TSV. Gaps when present estimated by clear x projection between previous x1 and following x0, ±4 px each edge. Empty unmeasured. No gap inferred across interruptions. Scope only rows below the first, figures and their own internal writing excluded.
""",file=n)
for l in open('raw'):
 if l.startswith('#'):print('\n'+l,file=n);continue
 if l.startswith('@'):
  s,p,a,X,Y,d=l[1:].split(maxsplit=5);i=0;B=[];continue
 b,o,*z=l.strip().split('|');x,y,r,h=[int(v)+int(k) for v,k in zip(b.split(),[X,Y,X,Y])];i+=1
 t.writerow([s,p,'07','s1A'+a,i,x,y,r,h,o,*((z+['',''])[:2]),'visible portion'])
 B.append((x,y,r,h))
 if l.startswith(' '):print('-',p,'s1A'+a,*(f(c) for f,c in zip([min,min,max,max],zip(*B))),d.strip(),file=n)
