"""Reproduce the shape nomination handoff from the Yale TIFFs without displaying images."""
import csv, hashlib, io, json, os, sys
from pathlib import Path
from collections import Counter
import PIL, numpy
from PIL import Image

root = Path(__file__).resolve().parents[4]
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert __debug__ and sys.dont_write_bytecode
assert sys.version_info[:3]==(3,9,6) and PIL.__version__=='11.3.0' and numpy.__version__=='2.0.2'
assert digest(root/'07-combinations/nominate.py')=='3bfc2ebf86eb4bfebdb6dcf2683c8e8cdbd5b2d98526b9397f27ec6b4709a31e'
assert digest(root/'10-checks/split.csv')=='06799b9c9c5f1d5704b4c8aba68c00dd1ee65d4331aca14ea866b03172631749'
sys.path.insert(0,str(root/'07-combinations'))
from nominate import nominate, cards

def keyed(path,field):
    with path.open(newline='') as f:
        rows=list(csv.DictReader(f))
    keyed={int(r[field]):r for r in rows}
    assert len(keyed)==len(rows)
    return keyed

idx=keyed(root/'../../index.csv','order')
test={k:r['group'] for k,r in keyed(root/'10-checks/split.csv','scan').items() if r['split']=='test'}
assert len(test)==28 and sorted(Counter(test.values()).values())==[2]*14
register=[]
for scan in sorted(test):
    rec=idx[scan]
    path=root/'../..'/rec['file']
    assert path.is_file() and path.stat().st_size==int(rec['bytes']) and digest(path)==rec['sha256']
    assert rec['yale_original_url']=='https://collections.library.yale.edu/download/tiff/'+rec['image_id']
    with Image.open(path) as im:
        assert im.format=='TIFF' and im.size==(int(rec['width']),int(rec['height']))
        assert im.width>520 and im.height>=1100
        crop=im.crop((200,100,im.width-200,1100))
        points=nominate(crop)
        sheet=cards(crop,points)
        original=[(x+200,y+100) for x,y in points]
        assert all(60<=x<crop.width-60 and 60<=y<crop.height-60 for x,y in points)
        assert all(0<=x-155<=x+165<=im.width and 0<=y-75<=y+75<=im.height for x,y in original)
        assert all(0<=x-220<=x+220<=im.width and 0<=y-140<=y+140<=im.height for x,y in original)
        assert sheet.size==(768,84*max(1,(len(original)+15)//16))
        buf=io.BytesIO()
        sheet.save(buf,format='PNG')
        register.append(dict(scan=scan,group=test[scan],index=rec,points=points,original=original,
                             sha=hashlib.sha256(buf.getvalue()).hexdigest()))
out=Path('independent.json')
with out.open('x') as f:
    json.dump(register,f)
print('Python',sys.version.split()[0], 'Pillow',PIL.__version__,'NumPy',numpy.__version__)
print('Rebuilt from 28 Yale TIFFs across 14 groups. Original hashes, references, image and crop bounds checked.')
print('Independent nomination register SHA-256',digest(out))
