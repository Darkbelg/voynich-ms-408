"""Extract embedded JPEGs with Poppler. Keep exact source files separate from the viewer."""
import hashlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from acquire import D, ORIG
from records import pdfs, oxford
from wellcome import wellcome
from scans import canvases

def image(book,i):
    if book in pdfs:
        return D/'pages'/book/f'p-{i-1:03}.jpg'
    return ORIG/book/f'{i:04}.jpg'
def thumb(book,i):
    return D/'thumbs'/book/f'{i:04}.jpg'
def preview(job):
    book,i=job
    path=image(book,i)
    out=thumb(book,i)
    if not out.exists() or path.stat().st_mtime>out.stat().st_mtime:
        with Image.open(path) as im:
            im.draft('RGB',(202,252))
            im.thumbnail((202,252))
            im.convert('RGB').save(out,quality=84,optimize=True)
def extract(book):
    src=ORIG/book/(book+'.pdf')
    ia=json.loads((ORIG/book/'ia.json').read_text())
    spec=next(x for x in ia['files'] if x['name']==src.name)
    n=int(ia['metadata']['imagecount'])
    assert int(spec['size'])==src.stat().st_size
    assert hashlib.file_digest(src.open('rb'),'sha1').hexdigest()==spec['sha1']
    rows=subprocess.check_output(['pdfimages','-list',src],text=True).splitlines()[2:]
    assert len(rows)==n and all(r.split()[0]==str(i) and r.split()[8]=='jpeg' for i,r in enumerate(rows,1))
    out=D/'pages'/book
    out.mkdir(exist_ok=True,parents=True)
    if not all(image(book,i).exists() and image(book,i).stat().st_mtime>=src.stat().st_mtime for i in range(1,n+1)):
        subprocess.run(['pdfimages','-j',src,out/'p'],check=True)
    return n
def prepare(book):
    if book in pdfs:
        n=extract(book)
    else:
        n=len(list(canvases(book)))
    (D/'thumbs'/book).mkdir(exist_ok=True,parents=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(preview,[(book,i) for i in range(1,n+1)]))
    print(book,n,flush=True)
if __name__=='__main__':
    for book in sys.argv[1:] or pdfs+oxford+wellcome+['sloane4016']:prepare(book)
