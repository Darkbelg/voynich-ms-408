from pathlib import Path
import json,re,subprocess,concurrent.futures,urllib.parse
def save(task):
    p,url=task
    f=Path(p);f.parent.mkdir(parents=True,exist_ok=True)
    if not f.exists():
        r=subprocess.run(['curl','-fsSL','--retry','2',url,'-o',p])
        if r.returncode:print('Missing',p,url)
def images():
    for i,c in enumerate(json.load(open('originals/vit.json'))['items'],1):
        yield (f'originals/vit/{i:03}.jpg',c['items'][0]['items'][0]['body']['id'])
    for p in sorted(set(re.findall('<img src="(img/[^"]+)"',open('originals/iiif.html').read()))):
        yield ('originals/'+p,urllib.parse.urljoin('https://iiif.io/api/image/2.1/',p))
    yield ('originals/blthumb.jpg','https://bl.digirati.io/thumbs/ark:/81055/vdc_100059906237.0x000001/full/156,200/0/default.jpg')
if __name__=='__main__':
    jobs=list(images())
    save(jobs[127])
    with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(save,jobs))
