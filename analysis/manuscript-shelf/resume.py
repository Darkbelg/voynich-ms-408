"""Continue interrupted Archive PDF transfers. Accept only the exact published file."""
from acquire import *
from mirrors import mirror
from scans import archive
from collection import archive_ids
import re
def fetch(book):
    assert book in archive_ids
    rel,canonical,*_=archive(book)
    dst=ORIG/rel
    meta=json.loads((dst.parent/'ia.json').read_text())
    spec=next(x for x in meta['files'] if x['name']==dst.name)
    size=int(spec['size'])
    if dst.exists():
        assert hashlib.file_digest(dst.open('rb'),'sha1').hexdigest()==spec['sha1']
        return
    part=max(dst.parent.glob(dst.name+'.*.part'),key=lambda p:p.stat().st_size,default=dst.with_suffix('.pdf.resume.part'))
    print(book,'remaining MB',(size-(part.stat().st_size if part.exists() else 0))//1000000,flush=True)
    links=[]
    for host in (meta['d1'],meta['d2']):
        assert re.fullmatch(r'[a-z0-9]+\.[a-z]+\.archive\.org',host) and meta['dir'].endswith('/items/'+book)
        links.append('https://'+host+meta['dir']+'/'+dst.name)
    for url in links+[canonical]:
        proc=subprocess.run(['curl','-fsSL','--proto','=https','--connect-timeout','20','--max-time','1200','-C','-','-w','%{http_code} %{content_type} %{url_effective}', '-o',str(part),url],capture_output=True,text=True)
        if part.exists() and part.stat().st_size==size and hashlib.file_digest(part.open('rb'),'sha1').hexdigest()==spec['sha1']:
            part.replace(dst)
            log('acquisition.jsonl',local=rel,url=url,response=proc.stdout,bytes=size,sha256=hashlib.file_digest(dst.open('rb'),'sha256').hexdigest(),verified_against='Archive Image Container PDF SHA-1')
            print('verified',book,flush=True)
            return
        log('attempts.jsonl',local=rel,url=url,error=proc.stderr.strip()[:170] or 'partial PDF')
    mirror(book)
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as pool:list(pool.map(fetch,sys.argv[1:]))
