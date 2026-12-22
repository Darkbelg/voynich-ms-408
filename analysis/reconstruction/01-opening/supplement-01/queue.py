from register import *
# Only subtract explicitly requested rectangles. Adjacent image context alone does not close an interval.
ws=read('targets.csv')
def remainder(area,rects):
 x,y,t,v=area
 cuts=sorted({y,v}|{q for r in rects for q in r[1::2] if y<q<v})
 for a,b in zip(cuts,cuts[1:]):
  last=x
  for l,h in union((max(x,i),min(t,j)) for i,k,j,m in rects if k<=a and m>=b and j>x and i<t)+[[t,t]]:
   if last<l:yield last,a,l,b
   last=h
out=[]
for d in read('followup-limits.csv'):
 s=int(d['scan']);assert s in dev
 pieces=list(remainder(rect(d),[rect(w) for w in ws if int(w['scan'])==s]))
 for box in pieces:
  out.append([s,panel[s],*box,'outside assigned targets',d['reason']])
write('queue.csv','scan panel x0 y0 x1 y1 status navigation_reason_before_followup',out)
print('residual rectangles',len(out))
