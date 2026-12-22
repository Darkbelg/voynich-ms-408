"""Generate the offline specimen keyboard and list of photographic references."""
from pathlib import Path
import base64,csv,hashlib,json,subprocess,tempfile
P=Path(__file__).resolve().parent
A=P.parent
def read(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
scans={int(s['order']):s for s in read(A/'grounding/sources.tsv')}
samples=json.loads((A/'parallel/samples.js').read_text().partition('=')[2].strip().rstrip(';'))
def crop(scan,box,angle=0):
    s=scans[scan]
    path=P/s['file']
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==s['sha256']
    with tempfile.TemporaryDirectory() as work:
        x,y,r,b=box
        img=Path(work)/'ink.png'
        subprocess.run(['vips','crop',path,img,str(x),str(y),str(r-x),str(b-y)],check=True)
        if angle:
            turn=Path(work)/'turn.png'
            subprocess.run(['vips','rotate',img,turn,str(-angle),'--background','248 245 237'],check=True)
            img=turn
        return dict(scan=scan,area=box,angle=angle,src='data:image/png;base64,'+base64.b64encode(img.read_bytes()).decode())
extra={'G13':(203009005,crop(203,[382,705,491,764])),
       'G19':(114040003,crop(114,[1299,1036,1377,1113],-48)),
       'G7b':(131008,crop(203,[496,172,701,286]))}
def specimen(g):
    if g['code'] in extra:return extra[g['code']]
    ink=samples['covers'][g['group']]
    return ink,samples['images'][str(ink)]
groups=[g for g in read(A/'parallel/groups.tsv') if g['symbol']]
groups.insert(7,dict(code='G7b',symbol='◬'))
rows=[]
cards=[]
for g in groups:
    ink,ref=specimen(g)
    n=ref['scan']
    s=scans[n]
    c=g['code']
    src=ref['src']
    row=dict(code=c,ink=ink,scan=n,folio='f'+s['yale_label'],box=' '.join(map(str,ref['area'])),
             rotation=ref.get('angle',0),file=s['file'],yale=s['yale_original_url'],retrieved=s['retrieved'],
             institution=s['institution'],sha256=s['sha256'])
    rows.append(row)
    cards.append(f"""<div class="tile"><button data-key="{g['symbol']}" title="Insert {c}" aria-label="Insert {c}">
        <img src="{src}" alt="Ink {ink}"><span class="ink">{g['symbol']}</span></button>
        <div><b>{c}</b> <a href="../parallel/index.html#{n}/0/{ink}" title="Ink {ink} · {row['box']}">{row['folio']}</a></div></div>""")
with open(P/'references.tsv','w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
(P/'index.html').write_text((P/'preview.in').read_text().replace('SCANDATA',crop(203,[1752,1320,2203,1466])['src']).replace('<!--keyboard-->',''.join(cards)))
