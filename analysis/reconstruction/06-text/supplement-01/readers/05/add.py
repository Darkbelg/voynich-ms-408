import sys,csv,re
n=int(sys.argv[1]);p=['108r','108v','111r','111v'][n-193]
with open('spans.tsv','a') as f,open('notes.md','a') as g:
 t=csv.writer(f,delimiter='\t')
 if not f.tell():t.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in sys.stdin:
  if not s.strip():continue
  if s.startswith('#'):print(n,s[1:].strip(),file=g);continue
  l,y,b,*a=s.split()
  for j,w in enumerate(a[:-1]):
   x,d=re.match(r'(\d+)(.*)',w).groups();e=re.match(r'\d+',a[j+1])[0]
   if '/' in d:d,e=d.split('/')
   gap=''
   if '=' in d:d,gap=d.split('=')
   assert int(e)>int(x) and d,(s,w)
   t.writerow([n,p,'05',l,j+1,x,y,e,b,d,'contact or superposition' if '^' in d or '_' in d else 'join unclear' if '?' in d else '',gap,'uncertain' if '?' in d else 'visible'])
