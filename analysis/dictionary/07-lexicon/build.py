"""Rebuild the offline image dictionary from Yale TIFFs and the separate visual records. Run with Python 3 on macOS."""
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import struct
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
IMAGES={int(r['order']):r for r in csv.DictReader((ROOT/'index.csv').open())}
FOLDERS=['core','early','plants','bands','pools','foldout','labels','stars','late']
ASSETS=HERE/'ink'
ASSETS.mkdir(exist_ok=True)

def cut(task):
    scan,coords,turn=task
    left,top,right,bottom=coords
    key='-'.join(map(str,[scan,*coords,turn]))
    file=ASSETS/(key+'.png')
    width,height=right-left,bottom-top
    if not file.exists():
        temp=file.with_suffix('.part.png')
        subprocess.run(['sips','-s','format','png','-c',str(height),str(width),'--cropOffset',str(top),str(left),str(ROOT/IMAGES[scan]['file']),'--out',str(temp)],check=True,stdout=subprocess.DEVNULL)
        if turn:
            subprocess.run(['sips','-r',str(turn),str(temp),'--out',str(temp)],check=True,stdout=subprocess.DEVNULL)
        temp.replace(file)
    data=file.read_bytes()
    size=struct.unpack('>II',data[16:24])
    assert size==((height,width) if turn in (90,270) else (width,height)),file
    return dict(src='ink/'+file.name,w=size[0],h=size[1],sha256=hashlib.sha256(data).hexdigest())

def task(e,k):
    return e['scan'],tuple(e[k]),e['turn']

def locate(e):
    """Return original crop's location in the locally upright context."""
    x,y,r,b=e['context']
    l,t,u,v=e['box']
    return {0:[l-x,t-y,u-x,v-y],90:[b-v,l-x,b-t,u-x],180:[r-u,b-v,r-l,b-t],270:[t-y,r-u,v-y,r-l]}[e['turn']]

entries=[]
jobs={}
for folder in FOLDERS:
    for number,item in enumerate(json.loads((HERE/'readings'/(folder+'.json')).read_text()),1):
        item['id']=f'{folder}-{number:02}'
        item['reader']=folder
        for e in item['examples']:
            im=IMAGES[e['scan']]
            a,b,c,d=e['box']
            x,y,r,t=e['context']
            assert 0<=x<=a<c<=r<=int(im['width']) and 0<=y<=b<d<=t<=int(im['height']), (item['id'],e)
            assert e['turn'] in (0,90,180,270)
            assert (ROOT/im['file']).is_file()
            assert (HERE.parent/'06-viewer/frames'/(im['image_id']+'.png')).is_file()
            for k in ['box','context']:
                jobs[task(e,k)]=None
        entries.append(item)
with ThreadPoolExecutor(max_workers=4) as pool:
    assets=dict(zip(jobs,pool.map(cut,jobs)))
with (HERE/'sources.csv').open('w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['entry','role','folio','scan','part','x0','y0','x1','y1','degrees_clockwise','crop','sha256','local_tiff','yale_original_url','source_sha256'])
    for item in entries:
        for e in item['examples']:
            im=IMAGES[e['scan']]
            e['folio']=im['yale_label']
            e['file']='../../../'+im['file']
            e['url']=im['yale_original_url']
            e['page']='../06-viewer/frames/'+im['image_id']+'.png'
            for k in ['box','context']:
                meta=assets[task(e,k)]
                e[k+'Image']={s:meta[s] for s in ('src','w','h')}
                writer.writerow([item['id'],e['role'],e['folio'],e['scan'],k,*e[k],e['turn'],meta['src'],meta['sha256'],e['file'],e['url'],im['sha256']])
            e['highlight']=locate(e)
            l,t,r,b=e['highlight']
            assert 0<=l<r<=e['contextImage']['w'] and 0<=t<b<=e['contextImage']['h']
(HERE/'entries.js').write_text('const entries = '+json.dumps(entries,ensure_ascii=False,indent=1)+';\n')
print(len(entries),'entries,',sum(len(i['examples']) for i in entries),'observations,',len(assets),'images')
