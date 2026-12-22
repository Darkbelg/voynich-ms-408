"""Register library originals and supporting figures."""
import csv,os,datetime,hashlib,subprocess,re,html
from pathlib import Path
from urllib.parse import urljoin,urlsplit,quote
from concurrent.futures import ThreadPoolExecutor
os.chdir(Path(__file__).parent)
B='Biblioteca Estense Universitaria, Modena'
D='David Juste, Ptolemaeus Arabus et Latinus'
BE='https://bibliotecaestense.cultura.gov.it/info/img/mss'
A=BE+'/i-mo-beu-alfa.w.8.20'
out=Path('originals')
(out/'figures').mkdir(exist_ok=True)
files={A+'.pdf':('lat697.pdf',B,'Lat. 697, α.W.8.20, PDF produced 2011-12-23'),A+'.html':('lat697.html',B,'Facsimile download and conditions'),BE+'.html':('index.html',B,'Digital catalogue, item 62, 2011-12-22'),'https://ptolemaeus.badw.de/ms/644':('juste.html',D,'MS 644, 2023-05-15')}
for url,(filename,inst,version) in list(files.items()):
 if not filename.endswith('html'):continue
 page=(out/filename).read_text(encoding="latin1")
 for img in re.findall(r'<img.*?src=["\x27]?([^"\x27 >]*)',page,re.I):
  u=urljoin(url,html.unescape(img))
  if 'webstats.' in u:continue
  if u.startswith('http://i.creativecommons'):u=u.replace('http:', 'https:')
  u=quote(u,safe=':/?=&%()+,')
  name='figures/'+Path(urlsplit(u).path).name
  files[u]=(name,inst,'Image for '+filename)
def get(pair):
 u,(name,inst,v)=pair
 f=out/name
 err=''
 if not f.exists():
  try:
   tmp=f.with_suffix(f.suffix+'.tmp')
   subprocess.run(['curl','-fsSL','--max-time','24','--retry','1',u,'-o',str(tmp)],check=True,capture_output=True)
   if b'<html' in tmp.read_bytes()[:400].lower():raise ValueError('HTML instead of image')
   tmp.rename(f)
  except Exception as e:
   err=(e.stderr.decode().strip() if hasattr(e,'stderr') else str(e))
 date=str(datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).date()) if f.exists() else str(datetime.datetime.now(datetime.timezone.utc).date())
 return [str(f),u,inst,date,v,hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else '',err]
with ThreadPoolExecutor(max_workers=4) as pool:
 rows=list(pool.map(get,files.items()))
with open('sources.tsv','w') as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow(['path','url','institution_or_author','date_utc','version_or_scope','sha256','error'])
 w.writerows(rows)
print(len(rows),'sources',sum(bool(x[-1]) for x in rows),'missing')

