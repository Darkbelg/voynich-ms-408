"""Archive institutional records and manuscript reproductions, keeping failures separate."""
from pathlib import Path
import requests,datetime,csv,hashlib,time,sys,concurrent.futures,threading,os
root=Path(__file__).resolve().parent
os.chdir(root)
lock=threading.Lock()
def save(filename, url, inst, note='',tries=2):
 dest=Path('originals')/filename
 dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists(): return dest
 valid=False
 for i in range(tries):
  try:
   r=requests.get(url,timeout=(10,75))
   r.raise_for_status()
   data=r.content
   if not data: raise ValueError("empty response")
   if filename.endswith('.json'): r.json()
   if filename.endswith('.jpg') and data[:2]!=b'\xff\xd8': raise ValueError('Not jpeg')
   if filename.endswith('.pdf') and data[:4]!=b'%PDF': raise ValueError('Not pdf')
   if any(x in data[:10000].lower() for x in [b'just a moment...',b'<title>captcha',b'<title>security check',b'<title>attention required']): raise ValueError('Human verification')
   dest.write_bytes(data)
   valid=True
   break
  except Exception as e:
   reason=str(e)
   if '403 Client' in reason or '404 Client' in reason: break
   if i<tries-1:time.sleep(3)
 with lock:
  source=Path('sources.tsv' if valid else 'missing.tsv')
  header=['path','url','institution','retrieved_UTC','version','sha256','bytes','notes'] if valid else ['path','url','institution','attempt_UTC','reason']
  row=[str(dest),url,inst,str(datetime.datetime.now(datetime.timezone.utc).date())]
  if valid:
   row.extend([r.headers.get('Last-Modified',r.headers.get('ETag','undated')),hashlib.sha256(data).hexdigest(),str(len(data)),note])
  else: row.append(reason)
  with source.open('a') as f:
   writer=csv.writer(f,delimiter='\t',lineterminator='\n')
   if f.tell()==0:writer.writerow(header)
   writer.writerow(row)
  print(filename,len(data) if valid else reason,flush=True)
 if valid: return dest
def batch(items,threads=3):
 with concurrent.futures.ThreadPoolExecutor(threads) as ex: return list(ex.map(lambda item:save(*item),items))
morg='The Morgan Library & Museum'
yale='Yale University Library'
if __name__=='__main__':
 batch([
 ('paneth/fama.html','https://fama.irht.cnrs.fr/en/manuscrit/37511','IRHT-CNRS, FAMA','2015'),
 ('paneth/galeno.html','https://galenolatino.com/manoscritti.php?id=667','Galeno Latino, Marchiaro and Lucchetti','October 2022'),
 ('paneth/yale.html','https://collections.library.yale.edu/catalog/16960307',yale),
 ('paneth/manifest.json','https://collections.library.yale.edu/manifests/16960307',yale),
 ('paneth/guide.html','https://guides.library.yale.edu/c.php?g=295886&p=1972828',yale),
 ('m355/catalogue.html','https://www.themorgan.org/manuscript/112380',morg),
 ('m355/015.html','https://ica.themorgan.org/manuscript/page/15/112380',morg),
 ('m873/catalogue.html','https://www.themorgan.org/manuscript/159345',morg),
 ('m873/001.html','https://ica.themorgan.org/manuscript/page/1/159345',morg),
 ('m735/catalogue.html','https://www.themorgan.org/manuscript/143827',morg),
 ('m735/exhibition.html','https://www.themorgan.org/press/2002/picturing-natural-history-exhibition',morg),
 ])
