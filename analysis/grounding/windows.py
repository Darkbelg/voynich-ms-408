"""Exploratory test of the opening at all single-run locations, with shuffled controls."""
from challenge import book_all
from study import *
import random
def select_windows():
    book=book_all()
    out=[]
    for n,runs in book.items():
        counts=Counter(w.segment for w in runs.values())
        lone=[w for w in runs.values() if counts[w.segment]==1]
        cases=[w for w in lone if w.seq[:3]==('G64','G57','G63')]
        others=[w for w in lone if w not in cases]
        edges=sorted((abs(len(w.seq)-len(v.seq)),w.distance(v.x,v.y),w.r,v.r) for w in cases for v in others)
        used=set()
        mates={}
        for d,dist,i,j in edges:
            if i not in mates and j not in used:mates[i]=j;used.add(j)
        for w in cases:
            for z in ([w,runs[mates[w.r]]] if w.r in mates else [w]):
                out.append(dict(pair=w.r,role='case' if w is z else 'comparison',**z.details()))
    random.Random(95883).shuffle(out)
    folder=Path('/tmp/ms408-windows')
    folder.mkdir(exist_ok=True)
    for k,row in enumerate(out,1):
        p=INDEX[row['scan']]
        tmp=folder/('tile-%02d.v'%k)
        f=folder/('%02d.jpg'%k)
        x,y=round(float(row['x']))-450,round(float(row['y']))-450
        a,b=max(0,x),max(0,y)
        width,height=min(int(p['width']),x+900)-a,min(int(p['height']),y+900)-b
        subprocess.run(['vips','crop',str(ROOT.parents[1]/p['file']),str(tmp),str(a),str(b),str(width),str(height)],check=True)
        subprocess.run(['vips','embed',str(tmp),str(f)+'[Q=95]',str(a-x),str(b-y),'900','900','--extend','white'],check=True)
        tmp.unlink()
        row['sample']=k
        row['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
    save(DES/'windows.tsv',out)
    print(len(out),Counter(r['role'] for r in out))
if __name__=='__main__':select_windows()
