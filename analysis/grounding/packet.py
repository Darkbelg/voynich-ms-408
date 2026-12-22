"""Small neutral packet. Coordinates refer to the unaltered Yale colour TIFF."""
from pathlib import Path
import random, subprocess, sys
from hashlib import sha256
root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'parallel/review'))
from make_queue import page_rows, save, edition

def packet(items, name):
    pages = edition()['pages']
    folder=Path('/tmp')/('ms408-'+name)
    folder.mkdir(exist_ok=True)
    records=[]
    random.Random(68151).shuffle(items)
    for k,(scan, row) in enumerate(items,1):
        ink, word, _, _, _, l,t,r,b,_=row
        p=pages[scan-1]
        x=max(0,min((l+r)//2-190,p['width']-380))
        y=max(0,min((t+b)//2-118,p['height']-236))
        f=folder/f'{k:02}.png'
        subprocess.run(['vips','crop',str(root.parents[1]/p['source']),str(f),str(x),str(y),'380','236'],check=True)
        records.append(dict(sample=k,scan=scan,ink=ink,word=word,left=l,top=t,right=r,bottom=b,
                         crop_x=x,crop_y=y,sha256=sha256(f.read_bytes()).hexdigest()))
    save(root/'design'/f'{name}.tsv', records)
if __name__=='__main__':
    packet([(n,r) for n,limit in ((175,6),(176,14))
            for r in [r for r in page_rows(n) if r[2]=='Group 3'][:limit]],'tops')
