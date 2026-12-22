import csv,statistics
from collections import Counter
def read(n):
 return list(csv.DictReader(open(n+'.tsv'),delimiter='\t'))
f=read('forms')
def fraction(a):
 return sum(a)/len(a) if a else None
for i in '12345678':
 print(i,*[k+''.join(str(sum(r['outcome']==s and r['type']==k and r['row'][0]==i for r in f)) for s in 'YNU') for k in 'TPSBD'])
for primary,rival in [('T','P'),('S','B'),('S','D')]:
 for strict,worst in [(False,False),(True,False),(False,True)]:
  scores=[]
  for k in (primary,rival):
   a=[r for r in f if r['type']==k and not (strict and int(r['margin']))]
   values=[(r['row'],r['outcome']=='Y' or (r['outcome']=='U' and k==rival)) for r in a if worst or r['outcome']!='U']
   scores.append({row:fraction([v for j,v in values if j==row]) for row,_ in values})
   print(k,Counter(r['outcome'] for r in a),fraction([v for _,v in values]),end=' ')
  shared=sorted(set(scores[0])&set(scores[1]))
  print(strict,worst,shared,[fraction([s[j] for j in shared]) for s in scores])
m=read('marks')
for states in [['in'],['in','?']]:
 a=[r for r in m if r['state'] in states]
 for i in '12345678':
  print(i,Counter((r['target'],r['control']) for r in a if r['page'][1]==i))
 print(Counter((r['target'],r['control']) for r in a))
# Every S also offers a first-slant test where a second free leg is a miss.
D=[r for r in f if r['type'] in 'DS']
with open('single.tsv','w') as stream:
 w=csv.writer(stream,delimiter='\t')
 w.writerow(['row','box','single_alone','first_even_if_followed_by_second'])
 for r in D:
  if r['type']=='D':w.writerow([r['row'],r['box'],r['outcome'],r['outcome']])
  else:w.writerow([r['row'],r['box'],'-', 'U' if r['row']=='72' and r['box'].startswith('593') else 'N'])
