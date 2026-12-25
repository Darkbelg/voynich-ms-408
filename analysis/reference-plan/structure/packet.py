"""Additional descriptive spacing audit. Images are unmodified crops in original pixels."""
from pathlib import Path
import csv, subprocess, hashlib, io
D=Path(__file__).resolve().parent
def read(p):
    with open(p) as inp: return list(csv.DictReader(inp,delimiter='\t'))
sources={int(Path(r['path']).name[:3]):r for r in read(D.parent/'sources.tsv') if r['path'].endswith('.tif')}
targets=[r for r in read(D/'boundary.tsv') if r['inks'].split()[0] not in ('183030024','196009019','198017019')]
assert len(targets)==44
(D/'spacing').mkdir(exist_ok=True)
data=io.StringIO()
out=csv.writer(data,delimiter='\t',lineterminator='\n')
out.writerow('n scan target_x0_y0_x1_y1 photo x0 y0 width height sha256'.split())
for i,r in enumerate(targets,1):
    s=int(r['inks'][:3])
    source=D.parent/sources[s]['path']
    x,y,a,b=map(int,r['box'].split())
    left,top=(x+a)//2-190,(y+b)//2-104
    img=D/'spacing'/f'{i:02}.png'
    if not img.exists():
        subprocess.run(['vips','crop',source,img,str(left),str(top),'380','208'],check=True)
    out.writerow([i,s,r['box'],img.relative_to(D),left,top,380,208,hashlib.sha256(img.read_bytes()).hexdigest()])
file=D/'packet.tsv'
if file.exists(): assert file.read_text()==data.getvalue()
else: file.write_text(data.getvalue())
print('Checked',len(targets),'additional photographs')
