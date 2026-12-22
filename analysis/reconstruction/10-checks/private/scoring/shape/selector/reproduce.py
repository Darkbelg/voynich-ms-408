# Recovered from the original generation command. The two arrays below
# expand the original JS JSON.stringify(load("r")) and JSON.stringify(load("n")).
# Rows retain the provisional visual codes and spaces from the batch lists.
# Run only in a separate copy of the sheet directory to regenerate outputs.
from PIL import Image
import numpy as np,csv
rows=["frrrrrfrfjjt rrrr rffftjYff fYfffff f","ffjjfrYYrgbfrfrf frffrfrrrfffffrr r","jTjYYrfr rYYYYrrr rrrYYrrHrYrfr rYY rfjrYjYYfYj frrrY rjffrrHfYj","YjYjYrfYYYrfYHYr rrrYYYYYjYrrYrfr Yjjjr fYrrrjYjYfr YrYjYrr","fjrrrjYjfrjjffrf fYjYfffYT","ffffffffrfjfrjff fjfffjY","frjrrrjjrjrjtrfr jjrTrYfrTjYffrrr YrrY","rjrjrrjr fYrYjfTj jYrYjrjjfrjr rjrj f","rfrfffr rffrfffff fffYjfjfffrTfjf","fYYrjf rffrjjffjj fjfff ffYjjfff","jjjjrrr rrYTrYrrY rfHr","rrfrrrfr rfrfTrff jrTrffrfrfrfr rff Yjrrrfj","ffjtjrYYjYjf r frr rrTjrrrYHrrjjYYY rrrrrrrrYYrTHrrr rjYrYrrrrYYr","TjTYYYYTYrrYfrrY YjrrYjT rTrTjrrf r rTYTrrTYrTTfrYrr TrrrYTrr","jjjjrrTrTr rrTrrr rrfrjrjTfrTYrYjr TrTrrrrr ffjfjrjr","jTjjjjjfjjjrj rYr rYrr rrYrffjrrYYf rrjrr","jYjYjfrffjrjfrjj rrjjjrffffffjr fj rrrTrjfrrj","YfTjYfrYjfj","jfjTjjTrrrrrTjYf rYrYrTrfrYrYrHrt rrTrrrjYrrrYYrrr TfrrTrYrfrrYfrrr YYYrYrrrYr rYYrrT rrrrYrYYrrTrr","rrrrrrr rfrTfrfjf ffffjrrfYYrYrYrr YTYjrrrrrYYrYrrT TrTrYrrrrrYrYYTr rTr","frrfjrfjrtTrTrrf frrrrYj rTr rf rTrr fHr","T rTjrrjrrrrrjHrr jrfrrrrrrHrrrrrr rrTrrrrrrffrYrrr frTYrrrrrrrrYrrr rfrrrfr rrYHjrY","TTffjfjfrYrTrrYf rffrTrTrfrrfYfHr rrTjjrrrrrrYrrfr rYrrrrHrYrfr r","ffjYrrjfTffrYjrt jr rfrtffrjrrrffj jrfrjYTfrrrrrYjf rrrrtjrrrr","YffjjYTr rrrTrrYY rrrrYTrfYTTY rYrr rrYrYrYTr rrYrrTr rfrfrYrrrrrrrrTY TjrfrYrfrTfYYTrr TrrrYYrYrfrrfrrr rrYYrrrrYrrr","YrrrrrrrrYrYYrrr rrYYrrrYrrrYfrrY rrrrYjYrYrrrYrrr rrrrrjjjr rrrrjrr rrrHffTrrrfrYfrY YjrrYYrrrrrfYYj","YYTYYjjrrTrrrYTr YjYrrTrrrrrrrrrY YrrrrrYYfYrrrjrY YrYrYYfYYrrYYYTr rYYYYrrYrrYYrYYr rrTYrrrYfrfrrfrr YrYTfr","jYjTjjrrrrfrYYYf frYrrrrrrrrjrrYr rYjrYrjYrYrrYYjT YrrrrfffffYrrrjj fYjfYfY rYrfrjrrr rjYrrrYYYrYrYYjr YTfrrrYrfYfrrrYr rrr"]
counts=[33,33,58,55,25,23,36,33,31,29,20,39,60,56,48,37,42,11,93,67,35,78,61,58,108,95,102,115]
with open('calls.csv','w') as f,open('landmarks.csv','w') as g:
 w=csv.writer(f);l=csv.writer(g)
 w.writerow(['sheet','card','call','reason']);l.writerow(['sheet','card','junction_x','junction_y','tip_x','tip_y','reach_px'])
 for i,row in enumerate(rows,1):
  s=str(i).zfill(2);a=np.array(Image.open(s+'.png').convert('L'),float)
  row=row.replace(' ','')
  assert len(row)==counts[i-1]
  for k,c in enumerate(row):
   if c in 'rfj':
    w.writerow([s,k+1,'N',c]);continue
   x=7+k%16*48;y=5+k//16*84
   p=a[y:y+74,x:x+34]
   d=np.maximum(np.percentile(p,70)-p,0)
   d=np.minimum(1,d/max(8,np.percentile(d,94)))
   X=max(range(21,30),key=lambda u:d[28:49,u-1:u+2].mean()-.013*abs(u-25))
   Y=max(range(27,36),key=lambda v:d[v-1:v+2,X-10:X].mean()-.025*abs(v-31))
   pts=[]
   for u in range(X-5,max(-1,X-26),-1):
    vs=np.where(d[Y-6:Y+7,u]>.49)[0]+Y-6
    if len(vs):pts.append((u,int(np.median(vs))))
    elif pts and pts[-1][0]-u>=2:break
   tx,ty=pts[-2] if len(pts)>1 else (None,None)
   end=Y;cx=X
   for v in range(Y+1,74):
    if v-end>3:break
    us=[u for u in range(max(0,cx-3),min(34,cx+4)) if d[v,u]>.47]
    if us:cx=int(np.median(us));end=v
   reason={'Y':'form','T':'tip','t':'tip','H':'reach','b':'base','g':'base'}[c]
   if tx==None or X-tx<10 or abs(ty-Y)>5:reason+='+tip'
   if end-Y<18 or abs(cx-X)>6:reason+='+reach'
   w.writerow([s,k+1,'Y' if reason=='form' else 'U',reason])
   l.writerow([s,k+1,X,Y,tx,ty,end-Y or None])
