"""Small inspection sheets. See each locations.tsv for original Yale coordinates."""
from photos import *
def sheet(name):
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        d=base/name
        f=d/'locations.tsv' if d.is_dir() else base/(name+'.tsv')
        files=[]
        for i,z in enumerate(csv.DictReader(open(f),delimiter='\t')):
            if 'left' in z:x,y,a,b=[int(z[k]) for k in ['left','top','right','bottom']]
            else:x,y,a,b=map(int,z['box'].split())
            file=Path(tmp)/str(i)
            crop(file,int(z['scan']),(x+a)//2,(y+b)//2,int(z['view_ccw']),354,156)
            files.append(str(file)+'.jpg')
        v('arrayjoin',' '.join(files),base/f'{name}-sheet.jpg[Q=95]','--across',4 if len(files)>12 else 3,'--shim',5)
for name in ['ink-a','ink-b','ink-c','ink-d','cups','near']:sheet(name)
