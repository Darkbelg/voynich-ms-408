import csv,cmath,math
labelled={7,9,11,13,17,19,20,23,26,27,29,30,34,38,39,40,43,45,46,47,48,50,52,53}
data=list(csv.DictReader(open('positions.csv')))
def norm(panel,top,bottom):
 return {int(r['id']):(complex(int(r['x']),int(r['y']))-(top+bottom)/2)/(bottom-top) for r in data if int(r['panel'])==panel and (panel==1 or int(r['id']) in labelled)}
a=norm(1,1224+780j,1209+2631j)
b=norm(2,3537+936j,3494+2569j)
def match(angle,flip,swap,t):
 mult=cmath.exp(1j*math.radians(angle+180*swap))
 edges={j:sorted((abs(z-(v.conjugate() if flip else v)*mult),k) for k,z in a.items()) for j,v in b.items()}
 pairs={}
 def augment(j,seen):
  for dist,k in edges[j]:
   if dist>t:break
   if k in seen:continue
   seen.add(k)
   if k not in pairs or augment(pairs[k][0],seen):
    pairs[k]=(j,dist)
    return True
  return False
 for j in b:augment(j,set())
 return sorted((round(dist*1851,1),k,j) for k,(j,dist) in pairs.items())
with open('alignments.csv','w') as f:
 w=csv.writer(f);w.writerow(['radius','degrees','reflected','swapped','matches','left-middle:distance_px'])
 for t in [.03,.05,.08]:
  scores=[]
  for angle in range(0,180,10):
   scores.append(0)
   for flip in range(2):
    for swap in range(2):
     result=match(angle,flip,swap,t)
     scores[-1]=max(scores[-1],len(result))
     w.writerow([t,angle,flip,swap,len(result),' '.join(f'{k}-{j}:{dist}' for dist,k,j in result)])
     if angle==0 and t==.05:print(flip,swap,result)
  print(t, scores, sum(v>=scores[0] for v in scores[1:]))
