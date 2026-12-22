import csv,sys
n=int(sys.argv[1])
with open('spans.tsv','w' if n==192 else 'a') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 if n==192:w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in sys.stdin:
  if s.startswith('#'):l=s.strip()[1:];i=0;continue
  i+=1
  b,o,a,*g=s.strip().split('|')
  w.writerow([n,'107v' if n==192 else '107r','04',l,i,*b.split(),o,a,* (g or ['']),'uncertain' if '?' in a else 'visible'])
