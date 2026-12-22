import csv,sys
n=int(sys.argv[1])
with open('raw.txt','a') as f:
 for s in sys.stdin:f.write(str(n)+' '+s)
with open('spans.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in open('raw.txt'):
  n,l,t,b,*rs=s.split()
  for i,r in enumerate(rs,1):
   x,y,d,*g=r.split(':');o,_,a=d.partition('/')
   w.writerow([n,'106v' if n=='190' else '106r','04',l,i,int(x)*10,t,int(y)*10,b,o,a,* (g or ['']),'uncertain' if '?' in d else 'visible'])
