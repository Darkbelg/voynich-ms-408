import sys,csv,os
n=int(sys.argv[1])
new=not os.path.exists('spans.tsv')
with open('spans.tsv','a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 if new:w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in sys.stdin:
  l,t,b,*runs=s.split()
  for i,r in enumerate(runs,1):
   x,y,d,*g=r.split(':');o,_,a=d.partition('/')
   w.writerow([n,'107v' if n==192 else '107r','04',l,i,x,t,y,b,o,a,* (g or ['']),'uncertain' if '?' in d else 'visible'])
