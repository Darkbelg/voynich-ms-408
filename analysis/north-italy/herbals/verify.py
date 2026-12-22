from pathlib import Path
from collections import Counter
import csv,hashlib
from PIL import Image
from volumes import volumes
def run():
 rows=list(csv.DictReader(open('sources.tsv'),delimiter='\t'))
 files={Path(x['path']) for x in rows if x['sha256']}
 assert files=={p for p in Path("originals").rglob('*') if p.is_file()}
 assert len(files)==sum(1 for x in rows if x['sha256'])
 print(f'Archived {len(files)} source files. {len(rows)-len(files)} failed requests recorded separately.')
 seen={}
 for x in rows:
  if x['sha256']:
   p=Path(x['path'])
   checksum=hashlib.sha256(p.read_bytes()).hexdigest()
   assert checksum==x['sha256'],p
   seen[p]=checksum
 print('All checksums and listed local paths verified.')
 for items in volumes():
  dims=[]
  digests=[]
  for file,url,inst,v in items:
   p=Path('originals')/file
   digests.append(seen[p])
   with Image.open(p) as im:
    dims.append(im.size)
    im.draft("RGB",(90,90))
    im.load()
  print(f"{inst} · {len(items)} of {len(dims)} digital images present and decoded from catalogue sequence. {len(set(digests))} unique files. Smallest width {min(x for x,y in dims)}. Smallest height {min(y for x,y in dims)}.")
  for h, n in Counter(digests).items():
   if n>1: print('Same bytes at scans', [i for i,k in enumerate(digests,1) if k==h])
if __name__=='__main__': run()
