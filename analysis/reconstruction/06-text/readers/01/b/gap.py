import csv,itertools
from PIL import Image
rows=list(csv.reader(open('spans.tsv'),delimiter='\t'))
with open('windows.tsv','w') as f:
 print('scan line order x0 y0 x1 y1',file=f)
 for row in rows[1:]:
  n,p,r,l,i,x,a,y,b=row[:9]
  if l not in ('M','N','P','Q') or i=='1':continue
  t='M' if l in ('M','N') else 'B'
  base=1420 if t=='M' else {'183':2990,'184':2880,'185':2870,'186':2840}[n]
  x=int(x);a=int(a);b=int(b)
  im=Image.open(n+t+'.png').crop((x-25,a-base,x+26,b-base)).convert('L')
  clear=[j for j in range(51) if im.crop((j,0,j+1,b-a)).getextrema()[0]>140]
  runs=[list(g) for k,g in itertools.groupby(clear,key=lambda j,c=iter(range(51)):j-next(c))]
  for run in runs:
   if run[0]<=27 and run[-1]>=23 and len(run)>=5:
    row[-2]=len(run)
    print(n,l,i,x-25+run[0],a,x-24+run[-1],b,file=f)
with open('spans.tsv','w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
