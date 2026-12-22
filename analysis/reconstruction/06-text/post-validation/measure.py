from probes import *
from collections import Counter
if __name__=='__main__':
 cand={(int(r['scan']),int(r['row']),r['candidate']):(int(r['x0']),int(r['x1'])) for r in read('candidates.csv')}
 out=[]
 for line in open('selected.txt'):
  key,*samples=line.split();s=int(key);assert len(samples)==len(bodies[s])
  a=np.asarray(Image.open(src[s]['local']).convert('L'))
  for n,sel in enumerate(samples,1):
   y=bodies[s][n-1];x=origin(s,n)
   pre=[s,n,x,y-9,y+10,f'probe-{s}-{(n-1)//24}.jpg',sel]
   if sel=='-':out.append(pre+['']*6);continue
   i,j=cand[s,n,sel];z=(i+j-1)//2
   widths=[]
   for threshold in (135,151,167):
    v=[b-a0 for a0,b in openings(a,y,x,threshold) if a0<=z<b]
    widths.append(v[0] if v else '')
   assert widths[1]==j-i
   out.append(pre+[i,j,z,*widths])
 write('lead-gaps.csv','scan row probe_x y0 y1 image chosen x0 x1 test_x width135 width151 width167',out)
 print(len(out),Counter(r[0] for r in out if r[-2]))
