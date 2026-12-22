"""Preserve original H 277 photographs linked by Montpellier's IIIF manifest."""
import csv, requests, hashlib, concurrent.futures, json, time, datetime
from pathlib import Path
from PIL import Image
from io import BytesIO
root=Path(__file__).parent
manifest=json.loads((root/'originals/manifest.json').read_text())
items=manifest['items']
order=[66,67,68,69,70,71,72,73,74,75,76,77,78,81,130,132,327,329,330,331,240,241,65,12,8]
tasks=order+[i for i in range(1,len(items)+1) if i not in order]
def one(n):
 c=items[n-1]
 u=c['items'][0]['items'][0]['body']['id']
 file=root/'originals'/'h277'/f'{n:03}.jpg'
 file.parent.mkdir(parents=True,exist_ok=True)
 last=''
 record=[str(file.relative_to(root)),u,'Bibliothèques des Universités de Montpellier, SCDI',datetime.datetime.now(datetime.timezone.utc).date(),f"H 277 {c['label']} — {c['metadata'][0]['value']['fr'][0]}"]
 for tryid in range(3):
  try:
   if file.exists(): b=file.read_bytes()
   else:
    r=requests.get(u,timeout=(8,25))
    r.raise_for_status()
    b=r.content
   im=Image.open(BytesIO(b))
   assert im.format=='JPEG',im.format
   im.verify()
   if not file.exists():file.write_bytes(b)
   if n in order or n%40==0:print(n,len(b),im.size,flush=True)
   return record+[hashlib.sha256(b).hexdigest(),'',im.width,im.height]
  except Exception as e:
   last=str(e)
   if '40' in str(e)[:3] or 'cannot identify' in str(e):break
   time.sleep(1+tryid)
 print(n,last[:100],flush=True);return record+['',last,'','']
with (root/'images.tsv').open('w') as f, concurrent.futures.ThreadPoolExecutor(4) as pool:
 w=csv.writer(f,delimiter='\t')
 w.writerow(['local_path','original_url','author_or_institution','retrieved_UTC','version','sha256','missing_reason','width','height'])
 sample=one(66)
 if not sample[5]:w.writerow(sample);quit()
 for row in pool.map(one,tasks):w.writerow(row);f.flush()
