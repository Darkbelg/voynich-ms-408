import sys
with open('spans2.tsv','a') as f,open('notes2.md','a') as g:
 for line in sys.stdin:
  key,*parts=line.strip().split('|')
  n,p,l,x,y=key.split();boxes=[]
  for j,s in enumerate(parts):
   a,b,c,d,desc=s.split(' ',4);box=[int(i)+int(k) for i,k in zip([a,b,c,d],[x,y,x,y])];boxes.append(box)
   obs,alt,*gap=desc.split('/')
   print(n,p,'09',l,j+1,*box,obs,alt,*[gap[0] if gap else ''],'partial',sep='\t',file=f)
  print('-',n,p,l,*[fn(v) for fn,v in zip([min,min,max,max],zip(*boxes))],file=g)
