from pathlib import Path
import csv,sys,hashlib
from PIL import Image
here=Path(__file__).resolve().parent
root=here.parents[2]
def rows(path):
    with open(path,encoding='utf-8-sig') as f: return list(csv.DictReader(f))
split={int(r['scan']):r['split'] for r in rows(here.parent/'10-checks/split.csv') if 159<=int(r['scan'])<=182}
dev={s for s,v in split.items() if v=='development'}
assert dev==set(range(159,183))-{173,174}
src={int(r['order']):r for r in rows(root/'index.csv') if int(r['order']) in dev}
panels=[r for r in rows(root/'inventory/panels.csv') if int(r['scan']) in dev]
if __name__=='__main__':
    if sys.argv[1]=='prepare':
        for s,r in src.items():
            f=root/r['file']
            assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
            with Image.open(f) as im:
                assert im.size==(int(r['width']),int(r['height']))
                for p in (p for p in panels if int(p['scan'])==s):
                    piece=im.crop(tuple(int(p[k]) for k in ('left','top','right','bottom')))
                    piece.thumbnail((1150,1250))
                    piece.save(here/'context'/f"{s}_{p['panel']}.jpg",quality=92)
        print('verified',len(src),'scans',len(panels),'panels')
    else:
        s,*coords=map(int,sys.argv[1:])
        assert s in src
        with Image.open(root/src[s]['file']) as im:
            for i in range(0,len(coords),4):
                x,y,X,Y=coords[i:i+4]
                assert 0<=x<X<=im.width and 0<=y<Y<=im.height
                out=Path.cwd()/f'{s}_{x}_{y}_{X}_{Y}.png'
                im.crop((x,y,X,Y)).save(out)
                print(out)
