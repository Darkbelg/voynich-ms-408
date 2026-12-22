from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image,ImageDraw
T=D/'turns'
m=json.load(open(D/'maps.json'))
allboxes={(int(n),r['id']):r for n,rs in m.items() for r in rs}
info={(int(r['scan']),r['box']):r for r in read(T/'start.csv',',')}
zs={z['id']:z for p in pages for z in p['regions']}
raw=(D/'retrieval/data.js').read_text()
keys=[tuple(k) for k in json.loads(raw.split('const keys = ')[1].split(';')[0])]
hits=[json.loads(line.rstrip(','))for line in raw.split('const rows = [\n')[1].split('];')[0].splitlines()]
def available(k):
 return info[k]['exposure_warning']=='0' and k[0] not in (2,207,208) and not any(a<=k[0]<=a+5 for a in (37,83,127,145,178,195))
jobs=defaultdict(list)
records=[]
for k,vs in zip(keys,hits):
 n,key=k
 if not available(k) or info[k]['coverage']!='open':continue
 r=allboxes[k];z=zs.get(r.get('zone'),{});t=(-(z.get('turn')or 0)if z else r.get('turn') or 0)%360
 if z.get('kind')!='ring' and not 25<t<335:continue
 j=len(records)+1
 alt=next((v for v in vs if available(keys[v//10001]) and abs(n-keys[v//10001][0])>=5),None)
 other=keys[alt//10001]if alt else (0,'')
 records.append(dict(id=j,scan=n,box=key,view=z.get('kind','drawn'),turn=t,comparison=other[0],other=other[1],similarity=alt%10001 if alt else 0))
 for side,bk in enumerate((k,other)):
  if not bk[0]:continue
  b=allboxes[bk];region=zs.get(b.get('zone'))
  file=A/region['view'] if region else D/pages[bk[0]-1]['file']
  jobs[file].append((j,side,b.get('uv',b['b']),0 if region else b.get('turn',0)))
with open(T/'key.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
out={}
for file,items in jobs.items():
 with Image.open(file)as im:
  for j,side,(x,y,u,v),angle in items:
   idx=(j-1)//10
   if idx not in out:out[idx]=Image.new('RGB',(1010,1510),'#faf7ed')
   sheet=out[idx];d=ImageDraw.Draw(sheet)
   wd,ht=(u-x,v-y) if angle%180==0 else (v-y,u-x)
   scale=min(1.,330/max(wd,1),108/max(ht,1))
   w,h=round(239/scale),round(73/scale)
   if angle%180:w,h=h,w
   cx,cy=(x+u)//2,(y+v)//2
   tile=im.crop((cx-w,cy-h,cx+w,cy+h)).rotate(-angle,expand=True)
   if scale!=1:tile=tile.resize((478,146))
   l,t=38+side*486,2+151*((j-1)%10)
   sheet.paste(tile,(l,t));d.text((3,t+61),str(j),fill='black')
   for a in (-1,1):
    for c in (-1,1):
     px,py=l+239+a*(int(wd*scale/2)+3),t+73+c*(int(ht*scale/2)+3)
     d.line([(px-a*8,py),(px,py),(px,py-c*8)],fill='#c32522',width=2)
for i,sheet in out.items():sheet.save(T/f's{i+1}.jpg',quality=96,subsampling=0)
print(len(records),len(out),sum(not r['comparison']for r in records))
