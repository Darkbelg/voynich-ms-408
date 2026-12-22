import os,json,csv,hashlib,datetime,concurrent.futures as cf,subprocess
from pathlib import Path
from PIL import Image
o=Path("originals")
u="https://images.lib.cam.ac.uk/iiif/MS-ADD-09309-000-00009.jp2"
sources={"catalogue.html":"https://medieval.lib.cam.ac.uk/catalogue/University%20Library/MS-ADD-09309","manifest.json":"https://cudl.lib.cam.ac.uk/iiif/MS-ADD-09309","4r-info.json":u+"/info.json","4r-large.jpg":u+"/full/!1800,5400/0/default.jpg","4r-check.jpg":u+"/512,1792,1800,1600/full/0/default.jpg"}
c=json.load(open(o/'manifest.json'))['sequences'][0]['canvases']
for i in range(5):
 for j in range(3):
  x=1724*j;y=1608*i;h=min(1608,8039-y);sources[f'4r-{i}-{j}.jpg']=u+f'/{x},{y},1724,{h}/full/0/default.jpg'
for i,k in enumerate(c):
 if i!=9:sources[f'p{i:02}.jpg']=k['images'][0]['resource']['@id']+'/full/!2000,2000/0/default.jpg'
sources['tei.xml']='https://services.cudl.lib.cam.ac.uk/v1/metadata/tei/MS-ADD-09309/'
sources['waybred.html']='https://dsl.ac.uk/entry/dost/waybred'
def get(k):
 p=o/k
 if not p.exists():
  try:subprocess.run(['curl','-fsSL','--max-time','40','--retry','1',sources[k],'-o',str(p)],check=True)
  except Exception:print("failed",k,flush=True);return
 if k.endswith('jpg'):
  with Image.open(p) as im:im.verify()
def stitch():
 im=Image.new("RGB",(5172,8039))
 for i in range(5):
  for j in range(3):
   a=Image.open(o/f'4r-{i}-{j}.jpg');assert a.size==(1724,min(1608,8039-1608*i));im.paste(a,(1724*j,1608*i))
 im.save('derived/4r.png')
 im.crop((512,1792,4800,4700)).resize((2144,1454)).save('derived/passage.png')
def write():
 with open('sources.tsv','w') as f:
  print('path\turl\tinstitution\tretrieved\tversion\tsha256',file=f)
  for k,v in sources.items():
   p=o/k
   if p.exists():
    inst,version='Cambridge University Library','MS Add. 9309, IIIF 2'
    if k=='catalogue.html':version='Medieval Manuscripts in Cambridge Libraries, MS Add. 9309, Dr Clarck Drieshen'
    if k=='tei.xml':version='MS Add. 9309, Dr Clarck Drieshen, last logged change 2026-05-21'
    if k=='waybred.html':inst,version='Dictionaries of the Scots Language','DOST XII (2002), Waybred n.'
    print(p,v,inst,datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone.utc).date(),version,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t',file=f)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as t:
  list(t.map(get,list(sources)[:20]))
  write()
  try:stitch();print('stitched',flush=True)
  except Exception as e:print(e,flush=True)
  list(t.map(get,list(sources)[20:]));write()
