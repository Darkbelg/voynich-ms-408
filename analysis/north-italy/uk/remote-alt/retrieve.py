from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,requests,hashlib,datetime
files=[('bisson.pdf','https://tradlat.irht.cnrs.fr/IMG/pdf/BissonAldobrandino.pdf','Sebastiano Bisson / IRHT','2009 publication of thesis, 2001'),('bisson.html','https://tradlat.irht.cnrs.fr/Sebastiano-Bisson-Una-versione%2C107','Sebastiano Bisson / IRHT','Transcription'),('feryhue.html','https://www.sciencia.cat/db/imatges.htm?bib=37085','Sciència.cat / Françoise Fery-Hue','2025 article abstract, bibliography record 37085'),('bisson-intro.html','https://tradlat.irht.cnrs.fr/Sebastiano-Bisson-Una-versione','Sebastiano Bisson / IRHT','General overview of Latin witnesses')]
def download(t):
 filename,url,a,v=t
 f=Path('originals')/filename
 e=""
 try:
  if not f.exists():
   r=requests.get(url,timeout=18)
   r.raise_for_status()
   if filename.endswith('pdf'): assert r.content[:4]==b'%PDF','Not PDF'
   else: assert len(r.content)>250,'Page too short'
   f.write_bytes(r.content)
 except Exception as x:
  e=str(x)
 digest=hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else ''
 print(filename,url,digest,e)
 return [f.as_posix() if digest else '',url,a,datetime.datetime.now(datetime.timezone.utc).date(),v,digest,e]
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool, open('sources.tsv','w') as o:
  writer=csv.writer(o,delimiter='\t');writer.writerow('path url author retrieval_date version sha256 missing'.split());writer.writerows(pool.map(download,files))
