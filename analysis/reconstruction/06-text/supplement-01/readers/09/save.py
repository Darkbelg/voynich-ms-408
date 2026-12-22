import sys,csv,re
n=int(sys.argv[1]);p=next(r for r in csv.DictReader(open('../../sources.csv')) if int(r['scan'])==n)
def note(s):print(s,file=open('notes.md','a'))
k=6+len(set(r['line'] for r in csv.DictReader(open('spans.tsv'),delimiter='\t') if r['scan']==str(n) and r['line'].isdigit()))
if k==6:note('\n## '+str(n))
for l in sys.stdin:
 print(n,l.strip(),file=open('raw','a'))
 if l.startswith('#'):note(l[1:].strip());continue
 y,*parts=l.split()
 if ':' in y:id,y=y.split(':')
 else:k+=1;id=str(k)
 a,b=map(int,y.split('-'))
 xs=[int(re.match(r'\d+',v)[0])*10 for v in parts]
 for j,v in enumerate(parts[:-1]):
  desc=re.sub('^\\d+','',v)
  desc,_,g=desc.partition('+')
  desc,_,u=desc.partition('?')
  assert desc and xs[j]<xs[j+1],v
  print(n,p['panel'],'09',id,j+1,max(xs[j],int(p['x0'])),a,min(xs[j+1],int(p['x1'])),b,desc,u,g,'uncertain' if u else 'visible',sep='\t',file=open('spans.tsv','a'))
note(f'\nThrough row {k}.')
