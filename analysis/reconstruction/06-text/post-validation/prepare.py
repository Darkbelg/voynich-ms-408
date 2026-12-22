from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
S=range(187,191)
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def write(p,head,rows):
 with open(p,'w') as f:
  w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
if __name__=='__main__':
 nav=[r for r in read('../../coordination/post-validation-navigation.csv') if int(r['scan']) in S]
 pairs=[r for r in read('../../coordination/post-validation-pairs.csv') if r['team']=='06']
 assert [(r['reader'],int(r['first']),int(r['second'])) for r in pairs]==[('01',187,188),('02',188,187),('03',189,190),('04',190,189)]
 write('assignment.csv','reader scan position',[(r['reader'],r[k],i) for r in pairs for i,k in enumerate(['first','second'],1)])
 write('navigation.csv','scan panel left top right bottom',[list(r.values()) for r in nav])
 meta=[]
 for r in read('../../../../index.csv'):
  s=int(r['order'])
  if s not in S:continue
  p=Path('../../../..')/r['file']
  assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
  im=Image.open(p);w,h=im.size
  assert [list(t.values()) for t in nav if int(t['scan'])==s]==[[str(s),r['yale_label'],'0','0',str(w),str(h)]]
  meta.append([s,r['yale_label'],w,h,p,r['yale_original_url'],r['image_id'],r['sha256'],'Yale University Library, Beinecke MS 408','2026-12-17','unrecorded in index','indexed TIFF'])
  im.resize((w//4,h//4)).save(f'plates/{s}-overview.jpg',quality=96)
 write('sources.csv','scan panel width height local yale image_id sha256 institution access original_download version',meta)
