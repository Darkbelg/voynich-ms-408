"""Use the mirrors identified by Archive metadata and check the library PDF digest."""
import re,sys,json,hashlib
from concurrent.futures import ThreadPoolExecutor
from acquire import get,ORIG,TRUST
from scans import archive

def mirror(book):
    assert re.fullmatch('(ljs|cpp_10a_)[0-9]+',book)
    local,url,*_=archive(book)
    data=json.loads((ORIG/book/'ia.json').read_text())
    servers=[(data[k],data['dir']) for k in ('d1','d2')]
    servers += [(v['server'],v['dir']) for v in data.get('alternate_locations',{}).get('servers',[])]
    paths=[]
    for host,path in servers:
        assert re.fullmatch('[a-z0-9]+\\.[a-z]+\\.archive\\.org',host) and path.endswith('/items/'+book)
        TRUST.add(host)
        paths.append(f'https://{host}{path}/{book}.pdf')
    for src in paths+[url+'?download=1',url]:
        if get(local,src,360,0):
            expected=next(v['sha1'] for v in data['files'] if v['name']==book+'.pdf')
            assert hashlib.file_digest((ORIG/local).open('rb'),'sha1').hexdigest()==expected
            return
    print('Not saved',book,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(mirror,sys.argv[1:]))
