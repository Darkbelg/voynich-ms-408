import sys,csv
n=int(sys.argv[1])
p,w,h={193:('108r',2641,3787),194:('108v',2649,3706),195:('111r',2622,3783),196:('111v',2666,3697)}[n]
with open('notes.md','a') as f,open('spans.tsv','a') as g:
 t=csv.writer(g,delimiter='\t',lineterminator='\n')
 if g.tell()==0:
  t.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 print(input(),file=f)
 for line in sys.stdin:
  head,*rows=line.strip().split('|')
  name,y,b=head.split()
  print(name,rows[0].split()[0],y,rows[-1].split()[1],b,file=f)
  for a,row in enumerate(rows,1):
   x,r,desc=row.split(' ',2)
   ob,alt=desc.split('/')
   t.writerow([n,p,'05',name,a,x,y,r,b,ob,alt,int(x)-last if a>1 and int(x)>last+3 else '', 'uncertain' if '?' in desc else 'visible'])
   last=int(r)
