from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
safe={183:(150,2420),184:(370,2600),185:(150,2560),186:(280,2560),191:(150,2480),192:(300,2550),193:(155,2490),194:(310,2530),195:(125,2440),196:(360,2540),197:(135,2240),198:(360,2500),199:(120,2380),200:(220,2510),201:(145,2330),202:(430,2530),203:(135,2430),204:(260,2520),205:(140,2260)}
split={int(r['scan']):r['split'] for r in read('../../10-checks/split.csv')}
cov={int(r['scan']):r for r in read('../coverage.csv') if int(r['scan']) in safe}
orig={int(r['scan']):r for r in read('../sources.csv') if int(r['scan']) in safe}
assert all(split[s]=='development' for s in safe)
queue=read('../lead/queue.csv')
if __name__=='__main__':
 with open('sources.csv','w') as f,open('assignment.csv','w') as g:
  w=csv.writer(f);w.writerow(['scan','panel','x0','x1','y0','y1','prior_y_envelopes','continuation_y_candidates_only','local','yale','institution','access','version','sha256'])
  z=csv.writer(g);z.writerow(['reader','scan','position'])
  for r in read('../assignment.csv'):
   if int(r['scan']) in safe:z.writerow([r['reader'],r['scan'],sum(1 for t in read('../assignment.csv') if t['reader']==r['reader'] and int(t['scan']) in safe and int(t['position'])<=int(r['position']))])
  for s,(x,X) in safe.items():
   r=orig[s];p=Path('..')/r['local_from_06']
   assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
   w.writerow([s,r['panels'],x,X,100,3400,cov[s]['main_y_envelopes'],' '.join(t['central_y_approx'] for t in queue if int(t['scan'])==s and t['central_status']=='outside'),p,r['original_url'],r['source'],'2026-12-17',r['image_id'],r['sha256']])
   im=Image.open(p).crop((x,100,X,3400))
   if s==202:im.paste('white',(0,1780,65,2400))
   im.resize((im.width//2,1650)).save(f'plates/{s}-overview.jpg',quality=95)
   for y in range(100,3000,400):
    Y=min(3400,y+600)
    a=Image.new('RGB',(X-x+100,Y-y+48),'white');a.paste(im.crop((0,y-100,X-x,Y-100)),(50,24));d=ImageDraw.Draw(a)
    for u in range((x+49)//50*50,X,50):
     for v in [2,Y-y+26]:d.text((u-x+50,v),str(u),font_size=14,fill='black' if u%100==0 else 'gray',anchor='mt')
    for v in range(y,Y,25):
     for u in [5,X-x+56]:d.text((u,v-y+24),str(v),font_size=15,fill='black' if v%50==0 else 'gray',anchor='lm')
    a.save(f'plates/{s}-{y}.png',compress_level=1)

