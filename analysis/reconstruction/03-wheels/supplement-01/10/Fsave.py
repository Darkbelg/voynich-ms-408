import csv
out=csv.writer(open('F.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
boxes={}
for row in open('Fink'):
 p=row.split()
 if len(p)<5:
  if len(p)==3:n,panel=p[:2]
  k=p[-1]
  line='s1F'+k
  i=0
  continue
 i+=1
 gap=p.pop() if p[-1].isdigit() else ''
 a,b,c,d=map(int,p[:4])
 obs,_,alt=' '.join(p[4:]).partition('|')
 out.writerow([n,panel,'10',line,i,a,b,c,d,obs,alt,gap,'partial'])
 boxes.setdefault((n,panel,line),[]).append((a,b,c,d))
with open('F.md','w') as f:
 f.write(open('Fnotes').read())
 for key,bb in boxes.items():
  f.write(' '.join(key)+' '+str(tuple((min if j<2 else max)(v) for j,v in enumerate(zip(*bb))))+' from '+str(bb[0])+' to '+str(bb[-1])+'\n\n')
