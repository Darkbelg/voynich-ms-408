from local import *
from collections import defaultdict
spec=[];tasks=defaultdict(list)
for line in Path('windows.txt').read_text().splitlines():
 name,p,*v=line.split();s=int(panels[p]['scan']);q=tuple(map(int,v))
 assert intersect(q,safe(p))==q
 x,y,X,Y=q
 c=intersect((x-135,y-140,X+135,Y+140),safe(p))
 file=Path('guide')/(name+'_'+str(s)+'_'+'_'.join(map(str,c))+'.png')
 if not file.exists():
  with Image.open(source(s)) as im:im.crop(c).save(file)
 pair=next(i for i,e in enumerate([164,170,172,178,182]) if s<=e)
 spec.append((name,s,p,*q,*c,file))
 for n in (pair*2+1,pair*2+2):tasks[n].append(spec[-1])
h='id scan panel x0 y0 x1 y1 crop_x0 crop_y0 crop_x1 crop_y1 crop'
save('windows.tsv',h,spec)
for n,t in tasks.items():
 for b in sorted(set(r[0][0] for r in t)):
  path=Path(f'r{n:02}/{b}-guide.tsv')
  if not path.exists():save(path,h,sorted([r for r in t if r[0][0]==b],key=lambda r:(r[1],r[0]),reverse=n%2==0))
