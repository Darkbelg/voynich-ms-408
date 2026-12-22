"""Show upright pairs at the original scale and as direct pixel enlargements."""
from build import *
data={int(r['ink']):r for r in read('key.tsv')}
records=[]
def make(name,ids,across,scale,w=105,h=93,offset=0):
 with TemporaryDirectory() as d:
  files=[]
  for j,i in enumerate(ids):
   z=data[i];p=root/z['source'];l,t,r,b=map(int,z['box'].split())
   x=(l+r-w)//2+offset;y=(t+b-h)//2
   dst=Path(d)/f'{i}.png';v('crop',p,dst,x,y,w,h)
   files.append(str(dst))
   records.append(dict(image=name,place=j+1,ink=i,x=x,y=y,width=w,height=h,enlargement=scale))
  out=Path(d)/'array.png'
  v('arrayjoin',' '.join(files),out,'--across',across,'--shim','4','--background','255')
  v('resize',out,root/name,scale,'--kernel','nearest')
  for row in records[-len(ids):]:row['sha256']=sha(root/name)
make('f77r.png',[139030021,139030028],2,5,97,90)
make('f75v.png',[136052025,136052031],2,4,103,94)
make('three.png',[139030028,139030021,139036017],3,2,192,96,39)
make('same-row.png',[139016035,139016042,139023011,139023018,139030021,139030028],2,3,166,91,23)
make('match.png',[139023011,139023018,136052025,136052031],2,3,170,93,26)
make('all.png',[int(d['ink']) for d in sorted(data.values(),key=lambda d:(int(d['scan']),int(d['row']),int(d['cups']))) if d['original']],2,2,170,92,32)
save('details.tsv',records)
