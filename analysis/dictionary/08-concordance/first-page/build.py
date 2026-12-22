"""Publish the paired f1r visual records without merging the two readings."""
import base64
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
DIR=HERE.parent
OLD=DIR/'locations.csv'
IMAGE=DIR/'../06-viewer/frames/1006076.png'
ROOT=DIR.parents[2]
def rows(src,sep=','):
    with src.open(newline='') as f:
        yield from csv.DictReader(f,delimiter=sep)
def box(r):
    a,b,c,d=[int(r[k]) for k in ('x0','y0','x1','y1')]
    assert 0<=a<c<=2972 and 0<=b<d<=3766,r
    return [a,b,c,d]

def build():
    source=next(r for r in rows(ROOT/'index.csv') if r['order']=='3')
    assert source['image_id']=='1006076'
    assert hashlib.sha256((ROOT/source['file']).read_bytes()).hexdigest()==source['sha256']
    png=IMAGE.read_bytes()
    frame=next(r for r in json.loads((DIR/'../06-viewer/frames.json').read_text()) if r['scan']==3)
    assert hashlib.sha256(png).hexdigest()==frame['preview_sha256']
    layers={}
    with (HERE/'groups.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow('scan folio reading group line x0 y0 x1 y1 visible caution link record original yale sha256'.split())
        for layer in ('1','2'):
            count=Counter()
            data=layers[layer]=[]
            for part in 'abcdm':
                file=HERE/(part+layer+'.tsv')
                for i,r in enumerate(rows(file,'\t'),1):
                    assert len(r)==7 and all(r.values()) and not None in r,(file,i,r)
                    line=r['line']
                    count[line]+=1
                    key=line+'.'+str(count[line])
                    entry=dict(id=key,line=line,b=box(r),visible=r['visible'],note=r['caution'],file=file.name,row=i+1)
                    data.append(entry)
                    writer.writerow([3,'1r',layer,key,line,*entry['b'],entry['visible'],entry['note'],
                         '../index.html#3/'+layer+'/'+key,file.name+'#L'+str(i+1),'../../../../'+source['file'],source['yale_original_url'],source['sha256']])
            assert all(f'{b}{n}' in count for b,total in zip('ABCD',[5,3,10,6]) for n in range(1,total+1)),count
            print(layer,len(data),sum(v for k,v in count.items() if not k.startswith('M')),count)
    layers['old']=[dict(id=r['id'],line='Earlier',b=box(r),visible=r['visible'],note=r['caution'],
                    target=r['entry'],relation=r['relation']) for r in rows(OLD) if r['scan']=='3' and r['layer']!='context']
    assert len(layers['old'])==12
    data='const leafData='+json.dumps(layers,ensure_ascii=False).replace('</','<\\/')+';\n'
    (HERE/'groups.js').write_text(data)
    html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Scan 3 · f1r · Voynich manuscript</title><style>"""+(DIR/'style.css').read_text()+(HERE/'map.css').read_text()+"""</style>
<main id="main"></main><script>"""+data+(HERE/'map.js').read_text()+"""
const photo='data:image/png;base64,"""+base64.b64encode(png).decode()+"""';
function openMap(){const [_,layer,key]=location.hash.slice(1).split('/');mountLeaf(document.querySelector('main'),photo,layer,key,true)}
window.addEventListener('hashchange',openMap);openMap();
</script></html>"""
    (DIR/'scan-003.html').write_text(html)
if __name__=='__main__':build()
