from inputs import *
from collections import Counter
tracks=[list(map(int,l.split())) for l in open('tracks.txt')]
tops={(7,1,1):87,(7,11,1):95,(7,15,1):109,(7,20,1):107,(8,7,1):106,(21,1,1):182,(22,1,1):150,(33,2,1):155,(34,1,2):120,(59,8,1):151,(60,1,1):172}
counts=Counter();records=[]
for n,line in enumerate(open('lead-bands.txt')):
 s,x,y,t,v=tracks[n];counts[s]+=1
 for j,part in enumerate(line.strip().split('|'),1):
  a,b,desc=part.split(' ',2);a=int(a);b=int(b)
  text,_,alt=desc.partition('/')
  status='ink'
  if text[0] in '?!+':
   status={'?':'unreadable','!':'drawing','+':'isolated'}[text[0]];text=text[1:]
  lo,hi=sorted([y+(v-y)*(k-x)/(t-x) for k in (a,b)])
  records.append([s,idx[s]['yale_label'],'lead',f'{s:03}L{counts[s]:02}',j,a,int(lo)-tops.get((s,counts[s],j),83),b,int(hi)+51,text,alt,'',status])
write('lead-bands.tsv','scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status',records,'\t')
print(counts,len(records))
marks=read('lead-marks.csv')
assert all(None not in r and None not in r.values() for r in marks)
write('lead-marks.tsv','scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status',[r.values() for r in marks],'\t')
