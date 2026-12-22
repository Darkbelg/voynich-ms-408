"""Original top left coordinates, including native size Marsh images extracted from Hafez."""
from itertools import combinations
import csv
rows=list(csv.DictReader(open('../challenge/centres.csv')))
def take(side,k):
 return [complex(int(r['x_px']),int(r['y_px'])) for r in rows if r['group']==side and int(r['number'])==k][0]
group=sum(take('mini',n) for n in range(1,8))/7
# Horn at left on globe first, right on sky second in position (index 0). Refer to actual disks, not horn tips.
Oxford1=[286+182j,490+169j,427+610j]
Oxford2=[399+187j,199+174j,257+618j]
Paris=[518+507j,386+462j,405+700j]
L=[take('L',6),take('L',2),take('L',29)]
R=[take('NE',2),take('NE',1),take('NW',1)]
with open('geometry.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['test','reference1','reference2','check','mirror','predicted_x','predicted_y','actual_x','actual_y','error_px','error_over_reference_span'])
 def test(label,A,B,labels):
  for i,j in combinations(range(3),2):
   k=3-i-j
   for flip in [False,True]:
    v=(A[k]-A[i])/(A[j]-A[i])
    z=B[i]+(B[j]-B[i])*(v.conjugate() if flip else v)
    w.writerow([label,labels[i],labels[j],labels[k],flip,*[round(n,3) for n in (z.real,z.imag,B[k].real,B[k].imag,abs(z-B[k]),abs(z-B[k])/abs(B[j]-B[i]))]])
 for name,A,B in [('Marsh globe to sky',Oxford1,Oxford2),('Marsh sky to Paris',Oxford2,Paris)]:test(name,A,B,['horn A','horn B','eye'])
 for name,A in [('Teague left to right',L),('swap upper two',L[1::-1]+L[2:]),('replace eye by centre',L[:2]+[take('L',18)])]:
  test(name,A,R,['inner NE','outer NE','NW'])
with open('nearest.csv','w') as f:
 w=csv.writer(f);w.writerow(['group','no','x','y','distance_to_mean'])
 print('mean',group,'L',L,'R',R)
 for row in sorted([r for r in rows if r['panel']=='R' and r['group']!='mini'],key=lambda r:abs(complex(int(r['x_px']),int(r['y_px']))-group)):
  x,y=int(row['x_px']),int(row['y_px'])
  w.writerow([row['group'],row['number'],x,y,round(abs(complex(x,y)-group),2)])
