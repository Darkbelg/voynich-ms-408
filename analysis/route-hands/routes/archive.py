"""From routes/ with the saved Vatican manifest. Keep every available canvas as delivered."""
import csv,hashlib,json,concurrent.futures,subprocess
from pathlib import Path
from PIL import Image
p=Path('originals/urb')
p.mkdir(exist_ok=True)
def fetch(pair):
 i,c=pair
 fol=c['label']
 fn=Path('originals/urb-'+fol+'.jpg') if fol in ('1r','2r','58v','63r') else p/(str(i).zfill(4)+'.jpg')
 url=c['images'][0]['resource']['service']['@id']+'/full/full/0/default.jpg'
 try:
  if not fn.exists():
   tmp=fn.with_suffix('.part')
   r=subprocess.run(['curl','-sSLf','--max-time','35','--retry','1',url,'-o',str(tmp)],capture_output=True)
   if r.returncode:raise ValueError(r.stderr.decode().strip())
   with Image.open(tmp) as a:a.verify()
   tmp.rename(fn)
  with Image.open(fn) as a: dim=a.size
  return i,fol,fn,url,'Biblioteca Apostolica Vaticana • Urb.gr.76','2026-12-17',dim[0],dim[1],hashlib.sha256(fn.read_bytes()).hexdigest(),''
 except Exception as e:return i,fol,fn,url,'Biblioteca Apostolica Vaticana • Urb.gr.76','2026-12-17','','','',str(e)
if __name__=='__main__':
 source=json.load(open('originals/urb.json'))['sequences'][0]['canvases']
 with concurrent.futures.ThreadPoolExecutor(4) as pool,open('vatican.csv','w') as f:
  w=csv.writer(f);w.writerow(['canvas','folio','local','url','credit','retrieved','width','height','sha256','error'])
  for row in pool.map(fetch,enumerate(source,1)):
   w.writerow(row);f.flush()
   if row[-1]:print(row[0],row[-1],flush=True)
