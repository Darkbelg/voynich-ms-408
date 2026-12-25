"""Preserve original public images, recording the exact URLs and image membership."""
from pathlib import Path
import csv,hashlib,subprocess,json,time,concurrent.futures,sys
d=Path(__file__).resolve().parent
o=d/'originals'
(o/'cpg147').mkdir(exist_ok=True)
hd='https://digi.ub.uni-heidelberg.de'
kd='https://kdih.badw.de/datenbank'
items=[('manifest.json',hd+'/diglit/iiif/cpg147/manifest','Heidelberg University Library','IIIF 2'),('description.html',kd+'/handschrift/72/2/1','Bavarian Academy of Sciences and Humanities','KdiH 72.2.1'),('figure.jpg',kd+'/repro/72.2.1._Abb._2.jpg','Bavarian Academy of Sciences and Humanities','KdiH 72.2.1')]
for rec in json.loads((o/'manifest.json').read_text())['sequences'][0]['canvases']:
    url=rec['images'][0]['resource']['@id']
    assert url.startswith(hd+'/diglitData/image/cpg147/4/') and url.endswith('.jpg')
    items.append(('cpg147/'+url.split('/')[-1],url,'Heidelberg University Library',rec['@id'].split('/')[-1]+' '+rec['label']))
assert len(items)==len(set(s[0] for s in items))
def fetch(task):
    name,url,who,version=task
    dest=o/name
    if not dest.is_file() and '--save' in sys.argv:
        tmp=dest.with_suffix('.tmp')
        for sec in (0,1,4):
            time.sleep(sec)
            x=subprocess.run(['curl','-fsSL','--max-time','35',url,'-o',str(tmp)],capture_output=True)
            if x.returncode==0 and tmp.read_bytes()[:2]==b'\xff\xd8':
                tmp.rename(dest);break
        else:print(name,'unavailable',x.stderr[:120],flush=True)
    b=dest.read_bytes() if dest.exists() else b''
    return ['originals/'+name,url,who,version,'2026-12-24',len(b),hashlib.sha256(b).hexdigest() if b else 'unavailable']
items.sort(key=lambda t:0 if t[0].endswith(('134r.jpg','134v.jpg','132r.jpg','132v.jpg','136v.jpg')) else 1)
with concurrent.futures.ThreadPoolExecutor(4) as pool, (d/'external.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('path url author version date bytes sha256'.split())
    for i,r in enumerate(pool.map(fetch,items)):
        w.writerow(r)
        if i%80==0:print(i,r[0],r[5],flush=True);f.flush()
