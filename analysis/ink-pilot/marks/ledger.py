from PIL import Image,ImageDraw
from pathlib import Path
import csv
rows={r['id']:r for r in csv.DictReader(open('../pilot.csv'))}
def output(name,head,lines):
 with open(name+'.csv','w') as f:
  w=csv.writer(f);w.writerow(head.split());w.writerows(lines)
a=[];c=[];u=[];ims={}
for l in Path('lead.txt').read_text().splitlines():
 if l.strip().endswith('+'):
  p=l[:2];r=rows[p];i,j=int(r['crop_x0']),int(r['crop_y0']);continue
 if l[1] in '1234':
  p,cov,b,s,t=l.split('|')
  r=rows[p]
  ims[p]=Image.open('../'+r['context'])
  i,j=int(r['crop_x0']),int(r['crop_y0'])
  c.append([p,r['folio_or_panel'],*[r[k] for k in ('x0','y0','x1','y1')],cov])
  k='P'
 else:
  z,s,t=l.split('|'); k,b=z.split(' ',1)
 x,y,X,Y=map(int,b.split())
 n=len(a)+1
 a.append([n,p,'lead',k,x+i,y+j,X+i,Y+j,s,t])
 if k=='U':u.append((n,p,(x+X)//2,(y+Y)//2))
output('coverage','id folio x0 y0 x1 y1 sweep',c)
output('map','n id reader kind x0 y0 x1 y1 impression_at_first_pass alternative_or_limit',a)
def sheet(group,filename):
 im=Image.new('RGB',(4*339,((len(group)+3)//4)*182),'#eee')
 d=ImageDraw.Draw(im)
 for m,(n,p,x,y) in enumerate(group):
  xx,yy=m%4*339,m//4*182
  crop=ims[p].crop((x-65,y-40,x+101,y+40))
  im.paste(crop.resize((332,160)),(xx,yy+19))
  d.text((xx,yy),f'{n} {p} {x} {y}',fill='black')
  for off in [0,48]: d.line((xx+130+off*2,yy+6,xx+130+off*2,yy+18),fill='red',width=2)
 im.save(filename+'.png')
for h in range(0,len(u),28):sheet(u[h:h+28],'u'+str(h))
print(len(c),len(a),len(u))
dec={}
for l in Path('decisions.txt').read_text().splitlines():
 k,*nn=l.split()
 for j in nn:
  assert int(j) not in dec
  dec[int(j)]=k
assert set(dec)=={n for n,p,x,y in u}
sheet([t for t in u if dec[t[0]]=='free'],'free')
sites=[];g=[]
for line in Path('sites.txt').read_text().splitlines():
 n,x,y,base,res,control=line.split()
 n,x,y,base=map(int,(n,x,y,base))
 assert dec[n]=='free'
 p=a[n-1][1];r=rows[p]
 i,j=int(r['crop_x0']),int(r['crop_y0'])
 g.append((n,p,x,y+12))
 sites.append([n,p,x+i,y+j,base+j,res,x+48+i,control,'out' if x+48+i>=int(r['x1']) else ('Y' if control=='linked' else 'N'), 'separate' if p=='E4' else 'main'])
assert len(sites)==sum(v=='free' for v in dec.values())
sheet(g,'sites')
output('sites','n id center_x center_y body_y_at_x linked_below control_x control_body linked_control series',sites)
output('screen','n id review_status',[[n,p,dec[n]] for n,p,x,y in u])
im=Image.new('RGB',(4*306,5*178),'#eee')
d=ImageDraw.Draw(im);centers=[]
for m,(p,r) in enumerate(rows.items()):
 x=(int(r['x0'])+int(r['x1']))//2;y=(int(r['y0'])+int(r['y1']))//2
 centers.append([p,x-150,y-75,x+150,y+75])
 x-=int(r['crop_x0']);y-=int(r['crop_y0'])
 xx,yy=m%4*306,m//4*178
 im.paste(ims[p].crop((x-150,y-75,x+150,y+75)),(xx,yy+20))
 d.text((xx,yy),p,fill='black')
im.save('centres.png')
fixed=[]; assert len(centers)==len(Path('central.txt').read_text().splitlines())==20
for box,line in zip(centers,Path('central.txt').read_text().splitlines()):
 p,k,s=line.split('|'); assert p==box[0];fixed.append([*box,'lead',k,s])
output('centres','id x0 y0 x1 y1 reader comparison observation',fixed)
