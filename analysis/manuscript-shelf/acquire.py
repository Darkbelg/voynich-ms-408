"""Resumable, byte-preserving acquisition of public library facsimiles."""
import csv, subprocess, time, sys, os, hashlib, json, concurrent.futures as cf, threading
from urllib.parse import urlparse
from pathlib import Path
from datetime import datetime, timezone
from xml.etree import ElementTree as ET
from PIL import Image
D=Path(__file__).resolve().parent
ORIG=D/'originals'
lock=threading.Lock()
PENN='https://openn.library.upenn.edu'
TRUST={'openn.library.upenn.edu','archive.org','api.digitale-sammlungen.de','gallica.bnf.fr','bl.digirati.io','iiif.bodleian.ox.ac.uk'}
def log(path, **kw):
    with lock, open(D/path,'a') as f:f.write(json.dumps(dict(date=datetime.now(timezone.utc).isoformat(timespec='seconds'),**kw),ensure_ascii=False)+'\n')
def get(rel,url,timeout=45,retries=1):
    p=ORIG/rel
    if not p.resolve().is_relative_to(ORIG.resolve()) or urlparse(url).hostname not in TRUST or not url.startswith('https://'):raise ValueError((rel,url))
    if p.is_file():return True
    p.parent.mkdir(parents=True,exist_ok=True)
    part=p.with_suffix(p.suffix+f'.{os.getpid()}.part')
    for n in range(retries+1):
        try:
            proc=subprocess.run(['curl','-fsSL','--compressed','--proto','=https','--connect-timeout','12','--max-time',str(timeout),'-w','%{http_code} %{content_type} %{url_effective}', '-o',str(part),url],capture_output=True,text=True)
            if proc.returncode:raise ValueError(proc.stderr.strip()[:170])
            head=part.open('rb').read(1000)
            if p.suffix=='.jpg':
                with Image.open(part) as img:
                    assert img.format=='JPEG' and min(img.size)>50
                    img.load()
            elif p.suffix=='.json':assert json.load(part.open())
            elif p.suffix=='.xml':ET.parse(part)
            elif p.suffix=='.pdf':assert head.startswith(b'%PDF')
            elif p.suffix=='.html':assert b'html' in head.lower()
            else:raise ValueError('unknown extension')
            part.replace(p)
            log('acquisition.jsonl',local=rel,url=url,response=proc.stdout,bytes=p.stat().st_size,sha256=hashlib.file_digest(p.open('rb'),'sha256').hexdigest())
            if not (p.suffix=='.jpg' and p.stem.isdigit() and int(p.stem)%25):print('saved',rel,p.stat().st_size,flush=True)
            return True
        except (ValueError,OSError,ET.ParseError,AssertionError) as ex:
            if n==retries:
                log('attempts.jsonl',local=rel,url=url,error=str(ex))
                print('unavailable',rel,str(ex)[:75],flush=True);return False
            time.sleep(2**n)
def run(jobs,workers=3):
    with cf.ThreadPoolExecutor(workers) as pool:
        res=list(pool.map(lambda j:get(*j),jobs))
    print(sum(res),'of',len(res),'in this set',flush=True)
def penn(x):return ('0001','ljs419') if x=='ljs419' else ('0027','cpp_10a_'+x)
def records():
    jobs=[('openn/0027.html',PENN+'/html/0027.html'),('ljs419/ia.json','https://archive.org/metadata/ljs419'),
          ('sloane4016/manifest.json','https://bl.digirati.io/iiif/ark:/81055/vdc_100165172997.0x000001'),
          ('bodl130/manifest.json','https://iiif.bodleian.ox.ac.uk/iiif/manifest/cc1c2e51-8daf-49e9-b164-618d563d15d5.json'),
          ('canon408/manifest.json','https://iiif.bodleian.ox.ac.uk/iiif/manifest/db2fade4-61ee-4a11-a894-19361c551eed.json')]
    for x in ('ljs419','131','159','135','189','215'):
        coll,name=penn(x)
        root=PENN+'/Data/'+coll+'/'
        jobs.append((name+'/record.html',root+'html/'+name+'.html',30,0))
        jobs.append((name+'/record.xml',root+name+'/data/'+name+'_TEI.xml',30,0))
    run(jobs,4)
if __name__=='__main__':records()
