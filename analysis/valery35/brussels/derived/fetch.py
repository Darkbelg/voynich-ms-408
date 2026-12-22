import json,pathlib,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
a=json.load(open('originals/kbr-5097-manifest.json'))['items']
def get(i):
    url=a[i-1]['items'][0]['items'][0]['body']['id']
    assert url.startswith('https://iiif-image-server.kbr.be/iiif/3/')
    path=pathlib.Path('originals/5097-99') / f'p{i:02}.jpg'
    if not path.exists():
        temp=path.with_suffix('.part')
        r=subprocess.run(['curl','-fLsS','--max-time','90','--retry','2','-o',str(temp),url])
        if r.returncode: return print(i,'failed',flush=True)
        im=Image.open(temp)
        print(i,im.size,flush=True)
        im.verify()
        temp.rename(path)
order=list(dict.fromkeys([7,9,8,6,10,5,11,12,13,39,40,41,75,74,73,4,3,*range(1,len(a)+1)]))
list(ThreadPoolExecutor(5).map(get,order))
