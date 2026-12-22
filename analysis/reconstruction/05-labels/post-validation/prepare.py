from pathlib import Path
import csv,hashlib
from PIL import Image
root=Path('../../../..')
def rows(f):
 with open(f,encoding='utf-8-sig') as file:return list(csv.DictReader(file))
def write(path,h,data):
 with open(path,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,lineterminator='\n',delimiter='\t' if path.endswith('.tsv') else ',')
  w.writerow(h.split());w.writerows(data)
team=[r for r in rows('../../coordination/post-validation-pairs.csv') if r['team']=='05']
assert [(r['reader'],int(r['first']),int(r['second'])) for r in team]==[('05',173,174),('06',174,173)]
scans={173,174}
nav={int(r['scan']):r for r in rows('../../coordination/post-validation-navigation.csv') if int(r['scan']) in scans}
src={int(r['order']):r for r in rows(root/'index.csv') if int(r['order']) in scans}
if __name__=='__main__':
 write('navigation.csv','scan panel left top right bottom',[r.values() for r in nav.values()])
 write('assignment.csv','team reader first second',[r.values() for r in team])
 for s in sorted(scans):
  r=src[s];f=root/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
  with Image.open(f) as im:
   assert im.size==(int(nav[s]['right']),int(nav[s]['bottom']))==(int(r['width']),int(r['height']))
   im.thumbnail((1200,1550));im.save('context/%s.jpg'%s,quality=95)
  print(s,f,r['sha256'])
