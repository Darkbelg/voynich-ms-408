"""Preserve images displayed in the Persée online edition of Juste 2011."""
import concurrent.futures,urllib.request,re
from pathlib import Path
src=Path('originals')
def pictures():
    for part in (1,2):
        html=(src/f'juste{976+part}.html').read_text()
        for u in re.findall('data-content-url="(https://www.persee.fr/doc/page/[^"]+)"',html):
            n=int(u.split('_')[-2])
            name=f'justeT{part}-{n:03d}.jpg'
            yield name,u.replace('/doc/page/','/renderPage/')+'_710.jpg'
def get(item):
    name,u=item
    assert u.startswith('https://www.persee.fr/renderPage/dirht_0073-8212_2011_cat_81_1_')
    fn=src/name
    if fn.exists():return
    try:
        data=urllib.request.urlopen(u,timeout=25).read()
        if data.startswith(b'\xff\xd8'):
            fn.write_bytes(data)
        else: print('not jpg',name)
    except OSError as e: print(name,e,flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(get,pictures()))
