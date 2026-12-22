import sys
n,p,l=sys.argv[1:]
with open('spans.tsv','a') as f:
 for i,s in enumerate(sys.stdin,1):
  a,b,c,d,r=s.strip().split(' ',4)
  o,t,*g=r.split('|')
  print(n,p,'01',l,i,a,b,c,d,o,t,* (g or ['']),'visual',sep='\t',file=f)
