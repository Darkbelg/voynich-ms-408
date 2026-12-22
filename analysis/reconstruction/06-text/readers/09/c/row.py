import csv,sys
n=int(sys.argv[1])
ps=[r for r in csv.DictReader(open('../../../../../../inventory/panels.csv')) if int(r['scan'])==n]
for s in sys.stdin:
 if s.startswith('#'):
  print('\n'+s[1:].strip(),file=open('notes.md','a'));continue
 a,y,z,t=s.strip().split(' ',3)
 runs=t.split('|')
 for i,r in enumerate(runs):
  x,b,o=r.split(' ',2)
  o,_,alt=o.partition('/')
  gap=int(x)-last if i and int(x)-last>=10 else ''
  last=int(b)
  p=next(r for r in ps if int(r['left'])<=int(x)<int(r['right']))
  print(n,p['panel'],'09',a,i+1,x,y,b,z,o,alt,gap,'uncertain' if alt else 'visible',sep='\t',file=open('spans.tsv','a'))
 print(f'\n{a} ({runs[0].split()[0]},{y},{b},{z})',file=open('notes.md','a'))
