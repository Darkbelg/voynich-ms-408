import sys,csv
boxes={k:list(map(int,v)) for k,*v in map(str.split,open('boxesC'))}
with open('C.tsv','a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 if not f.tell():w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in sys.stdin:
  if s.startswith('@'):
   k,p=s[1:].split();x,y,*_=boxes[k[:7]];i=0;continue
  if s.startswith('+'):
   x,y,*_=boxes[s.strip()[1:]];continue
  b,d,*r=s.strip().split('|');i+=1
  w.writerow([k[3:6],p,'06',k,i,*[u+v for u,v in zip(map(int,b.split()),[x,y,x,y])],d,*(r+['',''])[:2],'partial'])
