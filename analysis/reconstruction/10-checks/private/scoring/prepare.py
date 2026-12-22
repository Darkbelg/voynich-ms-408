from pathlib import Path
import csv,hashlib,sys
from datetime import datetime
import PIL,numpy
from PIL import Image
assert (PIL.__version__,numpy.__version__)==('11.3.0','2.0.2')
home=Path(__file__).resolve().parent
team=home.parents[2]/'07-combinations'
root=home.parents[4]
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(team/'nominate.py')=='3bfc2ebf86eb4bfebdb6dcf2683c8e8cdbd5b2d98526b9397f27ec6b4709a31e'
sys.path.insert(0,str(team))
from nominate import nominate,cards
osplit=[r for r in csv.DictReader(open(home/'../../split.csv')) if r['split']=='test']
index={int(r['order']):r for r in csv.DictReader(open(root/'index.csv'))}
def original(s):
    file=root/index[s]['file']
    assert digest(file)==index[s]['sha256']
    return Image.open(file)
if __name__=='__main__':
    dest=home/'shape'
    (dest/'selector').mkdir()
    with open(dest/'nominations.csv','x') as nc,open(dest/'scans.csv','x') as sc:
        n=csv.writer(nc);w=csv.writer(sc)
        n.writerow(['id','scan','group','card','x','y'])
        w.writerow(['sheet','scan','group','folio','file_from_root','url','institution','local_date','image_id','sha256','x0','y0','x1','y1','count','sheet_sha256'])
        for j,r in enumerate(osplit,1):
            s=int(r['scan']);src=index[s]
            with original(s) as im:
                rect=(200,100,im.width-200,1100)
                crop=im.crop(rect)
                points=nominate(crop)
                sheet=cards(crop,points)
            p=dest/'selector'/f'{j:02}.png'
            sheet.save(p)
            w.writerow([f'{j:02}',s,r['group'],src['yale_label'],src['file'],src['yale_original_url'],'Yale University Library, Beinecke MS 408',datetime.fromtimestamp((root/src['file']).stat().st_mtime).date(),src['image_id'],src['sha256'],*rect,len(points),digest(p)])
            for k,(x,y) in enumerate(points,1):
                n.writerow([f'{j:02}-{k:03}',s,r['group'],k,x+200,y+100])
    assert len(osplit)==28
