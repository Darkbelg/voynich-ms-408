"""Register existing files and save larger photographs of the Belluno sections plus the Seller record and its figures."""
from pathlib import Path
import csv, datetime, re, subprocess, hashlib, os
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin
from PIL import Image
os.chdir(Path(__file__).parent)
base=Path('originals')
library='https://www.bphv.eu/en/content/liber-de-virtutibus-herbarum-decem-et-novem'
seller='Fabio Seller, Bibliotheca Philosophica Virtualis'
items=[('originals/seller.html',library,seller,'Liber de virtutibus herbarum decem et novem, Manuscripts, undated',None)]
for path in re.findall('(?:src|href)="([^"]+(?:jpg|jpeg|png|pdf|avif)[^"]*)"',(base/'seller.html').read_text()):
    u=urljoin(library,path)
    name=path.split('?')[0].split('/')[-1]
    if '/1024x1024/' in u: name='full-'+name
    if u in {x[1] for x in items}:continue
    existing=next((x for x in csv.reader(open('../../sky/aldebaran-medieval/sources.csv')) if x[1]==u),None)
    if existing and Path('../../sky/aldebaran-medieval/'+existing[0]).exists():
        items.append(('../../sky/aldebaran-medieval/'+existing[0],u,existing[2],existing[3],existing[4:6]))
    else:items.append(('originals/'+name,u,seller,'linked image, undated',None))
for r in csv.DictReader(open('../../garda-languages/books/sources.csv')):
    if r['shelfmark']!='Add MS 41623':continue
    label=r['location']
    if label in ['catalogue','manifest'] or re.match(r'f. (128|13[3-7]|14[01])[rv]$',label):
        items.append(('../../garda-languages/books/'+r['file'],r['original'],'British Library','Add MS 41623 '+label,[r['retrieved_or_attempted_utc'],r['sha256']]))
    if label not in ['f. 136v','f. 137r'] and re.match(r'f. (128|13[3-7]|14[01])[rv]$',label):
        u=re.sub('/full/[^/]+/0/', '/full/full/0/',r['original'])
        items.append(('originals/'+label[3:]+'.jpg',u,'British Library','Add MS 41623 '+label+' IIIF full',None))
def get(row):
    filename,url,who,what,prev=row
    f=Path(filename)
    try:
        if not f.is_file() and not prev:
            tmp=f.with_suffix(f.suffix+'.tmp')
            subprocess.run(['curl','-fsSL','--max-time','35','--retry','1','-o',str(tmp),url],check=True,capture_output=True)
            data=tmp.read_bytes()
            if f.suffix=='.jpg':
                with Image.open(tmp) as im:im.verify()
            if f.suffix=='.avif':assert b'ftyp' in data[:16]
            tmp.replace(f)
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        if prev:assert sha==prev[1]
        date=prev[0] if prev else str(datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).date())
        return (filename,url,who,what,date,sha,'')
    except Exception as e:
        msg=e.stderr.decode().strip() if isinstance(e,subprocess.CalledProcessError) else str(e)
        return (filename,url,who,what,str(datetime.datetime.now(datetime.timezone.utc).date()),'',msg)
with ThreadPoolExecutor(4) as pool:
    rows=list(pool.map(get,items))
with open('sources.tsv','w') as f:
    w=csv.writer(f,delimiter='\t')
    w.writerow(['path','url','creator','record','retrieved_or_attempted_utc','sha256','error'])
    w.writerows(rows)
print(len(rows), 'rows', sum(bool(x[5]) for x in rows),'saved')
for x in rows:
    if x[-1]:print(x[0],x[-1])

