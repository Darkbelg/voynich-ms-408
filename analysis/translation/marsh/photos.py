"""Lossless contextual windows from the ordinary colour scans."""
import csv, hashlib, io, sys
from pathlib import Path
from PIL import Image
BASE=Path(__file__).resolve().parent
def table(fn): return list(csv.DictReader((BASE/fn).open(),delimiter='\t'))
ledger=[]
check='--check' in sys.argv
def write(name,data):
    if check: assert (BASE/name).read_bytes()==data,name
    else: (BASE/name).write_bytes(data)
def plate(name,targets,cols,wh):
    out=Image.new('RGB',(wh[0]*cols,wh[1]*((len(targets)+cols-1)//cols)),'white')
    for j,r in enumerate(targets):
        file=BASE/r['local']
        checksum=hashlib.sha256(file.read_bytes()).hexdigest()
        assert checksum==next(s['sha256'] for s in table('sources.tsv') if s['local']==r['local'])
        x,y,a,b=map(int,r['boxes'].split())
        left,top=(x+a-wh[0])//2,(y+b-wh[1])//2
        box=left,top,left+wh[0]-4,top+wh[1]-4
        with Image.open(file) as im: out.paste(im.crop(box),(wh[0]*(j%cols),wh[1]*(j//cols)))
        ledger.append(dict(plate=name,row=j//cols+1,column=j%cols+1,source=r['local'],url=r['Yale'],sha256=checksum,
            scan=r['scan'],folio=r['folio'],ink=r['ink'],source_window=' '.join(map(str,box)),target=r['boxes']))
    enc=io.BytesIO()
    out.save(enc,format='PNG')
    write(name,enc.getvalue())
plate('tails.png',[r for r in table('pieces.tsv') if r['candidate']=='B'],3,(365,200))
focused={int(r['ink'].split()[0]):r for r in table('focus.tsv')+table('approximate.tsv')}
for r in table('focus.tsv'): focused[int(r['ink'].split()[0])]=r
plate('comparison.png',[focused[i] for i in [6002001,88004019,164019001,190032007,195031009,205048001]],2,(610,256))
plate('arms.png',[focused[i] for i in [6001009,88004029,13002002,164020032]],2,(410,258))
plate('ending.png',[focused[i] for i in [6010013,88013005,178011070]],3,(405,247))
plate('prefixes.png',[focused[i] for i in [6003023,88005020,164018018,13005009,88012011,164024039]],3,(403,230))
text=io.StringIO()
w=csv.DictWriter(text,fieldnames=ledger[0].keys(),delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(ledger)
write('windows.tsv',text.getvalue().encode())
