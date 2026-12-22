"""Preserve IIIF documentation example figures under the paths used by the local page."""
import concurrent.futures,csv,hashlib,subprocess,re
from pathlib import Path
from urllib.parse import urljoin
src='https://iiif.io/api/image/2.1/'
def save(link):
 url=urljoin(src,link)
 path=Path('originals')/link
 path.parent.mkdir(parents=True,exist_ok=True)
 if not path.exists():
  r=subprocess.run(['curl','-sSLf','--max-time','25',url,'-o',str(path)],capture_output=True)
  if r.returncode:return [path,url,'IIIF Consortium','2026-12-17','2.1.1','',r.stderr.decode().strip()]
 return [path,url,'IIIF Consortium','2026-12-17','2.1.1',hashlib.sha256(path.read_bytes()).hexdigest(),'']
links=sorted(set(x for x in re.findall(r'<img.*?src="([^"]+)',Path('originals/iiif.html').read_text()) if x.startswith('img/')))
with concurrent.futures.ThreadPoolExecutor(4) as pool,open('figures.csv','w') as f:
 w=csv.writer(f);w.writerow(['local','url','credit','retrieved','version','sha256','error'])
 for r in pool.map(save,links):
  w.writerow(r)
  if r[-1]:print(r)
