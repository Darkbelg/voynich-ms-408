"""Exploratory horizontal cuts. Seeds are explicit human choices, not a detector."""
from crossings import page,write,np
# y, successive peak seeds, note. Only 81r is an attempted census of a form.
pairs={
 '26r':[(438,[452,465],'solid'),(535,[1117,1132],'open'),(530,[1203,1216],'crossed'),(605,[1210,1226],'open'),(578,[593,609],'crossed solid')],
 '47r':[(539,[300,315],'opening'),(741,[367,380],'open'),(812,[978,995],'crossed'),(860,[1517,1535],'edge')],
 '80r':[(548,[705,716],'open'),(604,[794,809],'solid'),(598,[987,998],'open'),(575,[1356,1369],'open'),(578,[1688,1704],'open'),(522,[1726,1736],'edge')],
 '81r':[(800,[789,805],'1 yes'),(879,[1044,1057],'2 yes crowded'),(904,[1370,1386],'2 no'),(912,[1684,1698],'2 no'),(910,[539,553],'3 yes crowded'),(928,[905,918],'3 no'),(947,[1334,1349],'3 no')],
 '106r':[(243,[741,756],'open'),(231,[1816,1833],'open'),(238,[2019,2034],'open'),(301,[2131,2146],'solid'),(202,[2165,2175],'open'),(317,[586,604],'open')]}
other={
 '47r':[(675,[741,765,784,803],'1a'),(677,[1078,1100,1121,1137],'1b'),(783,[1257,1276,1292,1310],'2'),(834,[803,820,840,859],'3a'),(861,[1352,1374,1397],'3b'),(873,[1580,1601,1622,1644],'3c edge')],
 '80r':[(462,[612,634],'legs above'),(484,[609,632],'legs below')],
 '106r':[(252,[252,263],'star top'),(315,[271,283],'star ray'),(370,[254],'tail')]}
def measure(a,y,anchors,t):
 # Within 5 px of each seed, locate darkest 3-pixel horizontal mean.
 # Measure contiguous support at t times its own depth below background.
 data=a[y-2:y+3].mean(axis=0)
 bg=np.percentile(data[anchors[0]-15:anchors[-1]+16],95)
 z=bg-np.convolve(data,[.25,.5,.25],mode='same')
 out=[]
 for x in anchors:
  p=x-5+np.argmax(z[x-5:x+6]); l=r=int(p)
  while l>0 and z[l-1]>=t*z[p]:l-=1
  while r<len(z)-1 and z[r+1]>=t*z[p]:r+=1
  out.append((l,r,int(p),round(z[p],1)))
 return out
def fmt(xs):return ' '.join(map(str,xs))
def main():
 rows=[]
 for f in pairs:
  a=np.asarray(page(f))[:,:,1].astype(float)
  for kind,collection in [('uprights',pairs),('slants' if f=='47r' else 'drawing',other)]:
   for y,anchors,label in collection.get(f,[]):
    for t in [.35,.5,.65]:
     v=measure(a,y,anchors,t)
     mid=[(l+r)/2 for l,r,_,_ in v]
     gaps=[max(0,l-b-1) for (a0,b,*_), (l,r,*_) in zip(v,v[1:])]
     rows.append(dict(folio=f,kind=kind,label=label,y=y,seeds=fmt(anchors),fraction=t,
         peaks=fmt([q[2] for q in v]),depths=fmt([q[3] for q in v]),midpoint=fmt(mid),
         pitch=fmt(np.diff(mid)),width=fmt([r-l+1 for l,r,_,_ in v]),gap=fmt(gaps)))
 write('transects',rows)
if __name__=='__main__':main()
