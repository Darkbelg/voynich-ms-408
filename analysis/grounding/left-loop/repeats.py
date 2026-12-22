"""All neighbouring target pairs in a segment, not just apparent contrasts."""
from stats import *
h={r['run']:r for r in data if r['exact']}; arr=read(src)
folder=here/'pairs'
out=[];folder.mkdir(exist_ok=True)
for a,b in zip(arr,arr[1:]):
 if a['scan']!=b['scan'] or a['segment']!=b['segment'] or a['run'] not in h or b['run'] not in h:continue
 i,j=h[a['run']],h[b['run']]
 out.append(dict(id=0,scan=i['scan'],panel=i['panel'],segment=i['segment'],one=i['ink'],two=j['ink'],box1=i['box'],box2=j['box'],groups=i['exact']+' '+j['exact'],left=i['left']+j['left'],right=i['right']+j['right'],firm=i['firm']+j['firm'],gap=a['after']+'/'+b['before'],box_a=a['box'],box_b=b['box']))
out.sort(key=lambda t:(t['groups']!='A A',int(t['one'])))
for n,r in enumerate(out,1):
 r['id']=n
 bx=[list(map(int,r[k].split())) for k in ('box_a','box_b')]
 x,y,a,b=zip(*bx);left=max(0,min(x)-128);top=max(0,min(y)-150)
 source=sources[r['scan']]
 width=min(max(a)+128,int(source['width']))-left;height=min(max(b)+130,int(source['height']))-top
 r['crop']=f'{left} {top} {width} {height}'
 v('crop',base/source['file'],folder/f'{n:02}.png',left,top,width,height)
save('pairs.tsv',out)
save('pairs/sites.tsv',[{k:r[k] for k in ('id','scan','panel','segment','one','two','box1','box2','crop')} for r in out])
print(len(out))
