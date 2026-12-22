"""Reproduce the 86 Valencia page downloads from the two Somni mosaics."""
import concurrent.futures as futures
import pathlib, re, subprocess
from PIL import Image
root=pathlib.Path('originals')
def images():
    imgs=[]
    for page in [1,2]:
        imgs.extend(re.findall('uv_ms_0838_(\\d{4})_(\\w+)_x.jpg',(root/f'index{page}.html').read_text()))
    assert [int(n) for n,_ in imgs] == list(range(1,87))
    for n,id in imgs:
        width=1800 if id in ['f2v','f3r','f38r','f1r'] else 1350
        url=f'https://weblioteca.uv.es/cgi-bin/iipsrv.fcgi?FIF=/bdigital/europeana/servicio/ms/0838/uv_ms_0838_{n}_{id}.jp2&WID={width}&CVT=jpeg'
        yield (root/f'{id}.jpg',url)
def fetch(pair):
    fn,url=pair
    if not fn.exists():
        r=subprocess.run(['curl','-sSfL','--max-time','60','--retry','1',url],capture_output=True)
        if r.returncode or not r.stdout.startswith(b'\xff\xd8'):
            return ('failed',url,r.stderr)
        fn.write_bytes(r.stdout)
    with Image.open(fn) as im: im.verify()
    return ('ok',str(fn))
if __name__=='__main__':
    with futures.ThreadPoolExecutor(3) as pool:
        for resp in pool.map(fetch,images()):print(*resp,flush=True)
