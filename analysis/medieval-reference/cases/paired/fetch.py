"""One fixed manuscript, 386 Heidelberg canvases. Save only original native JPEGs."""
import subprocess,json,time,io,hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
root=Path('originals')
manifest=root/'manifest.json'
m=json.loads(manifest.read_text())
canvases=m['sequences'][0]['canvases']
assert len(canvases)==386
def urls(c):
 r=c['images'][0]['resource']
 return [r['@id'],r['service']['@id']+'/full/full/0/default.jpg']
def get(c):
 fname=urls(c)[0].split('/')[-1]
 path=root/fname
 if path.exists():return
 for url in urls(c):
  assert url.startswith("https://digi.ub.uni-heidelberg.de/")
  res=subprocess.run(['curl','-sSfL','--max-time','20',url],capture_output=True)
  time.sleep(0.35)
  if res.returncode or not res.stdout.startswith(b'\xff\xd8'):
   print('failed',url,res.stderr[:100],flush=True)
   continue
  img=Image.open(io.BytesIO(res.stdout))
  img.load()
  if img.size!=(c['width'],c['height']):print('size differs',url,img.size,flush=True)
  path.write_bytes(res.stdout)
  print('saved',fname,url,flush=True)
  return
if __name__=="__main__":
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(get,canvases[233:235]+canvases[:233]+canvases[235:]))
