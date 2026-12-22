"""Acquire public facsimiles for two identified books. No changes to existing JPEGs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
import io, json, sys, time, subprocess

def frames(witness):
    d=Path('cases') / witness / 'originals'
    if witness=='padua':
        pages=json.loads((d/'vat.json').read_text())['sequences'][0]['canvases']
        assert len(pages)==721
        for i,c in enumerate(pages,1):
            url=c['images'][0]['resource']['service']['@id']
            assert url.startswith('https://digi.vatlib.it/iiifimage/MSS_Vat.lat.4082/')
            path=d/(c['label']+'.jpg' if i in (429,430) else f'p{i:04}.jpg')
            res='full' if i in (429,430) else '1050,'
            yield i,c['label'],path,[url+'/full/'+res+'/0/default.jpg',url+'/full/full/0/default.jpg']
    if witness=='ghent':
        pages=json.loads((d/'ghent.json').read_text())['items']
        assert len(pages)==219
        for i,c in enumerate(pages,1):
            url=c['items'][0]['items'][0]['body']['service'][0]['id']
            orig=c['rendering'][0]['id']
            assert url.startswith('https://eu-img02.ext.exlibrisgroup.com/') and orig.startswith('https://libcatalog.ugent.be/view/delivery/')
            res='full' if i in (14,217) else '1800,'
            urls=[url+'/full/'+res+'/0/default.jpg', orig]
            if res=='full': urls.reverse()
            yield i,c['label']['none'][0],d/f'{i:03}.jpg',urls

def get(f):
    i,label,path,urls=f
    if path.exists(): return
    for j,url in enumerate(dict.fromkeys(urls)):
        res=subprocess.run(['curl','-fsSL','--max-time','55',url],capture_output=True)
        time.sleep(0.45)
        if res.returncode or not res.stdout.startswith(b'\xff\xd8'):
            print('failed',i,j,res.stderr[:90],flush=True)
            continue
        try:
            im=Image.open(io.BytesIO(res.stdout)); im.load()
        except OSError: continue
        path.write_bytes(res.stdout)
        print('ok',i,j,*im.size,flush=True)
        return

if __name__=='__main__':
    data=list(frames(sys.argv[1]))
    if len(sys.argv)>2:
        data=[data[int(i)-1] for i in sys.argv[2:]]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(get,data))
