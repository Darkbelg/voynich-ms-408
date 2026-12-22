import sys,csv
boxes={k:list(map(int,v)) for k,*v in map(str.split,open('boxes4'))}
with open('spans4.tsv','a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 if not f.tell():w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in sys.stdin:
  if s.startswith('@'):
   k,p=s[1:].split();x,y,*_=boxes[k];i=0;continue
  b,d,*r=s.strip().split('|');i+=1
  w.writerow([k[2:5],p,'06',k,i,*[u+v for u,v in zip(map(int,b.split()),[x,y,x,y])],d,*(r+['',''])[:2],'partial'])
