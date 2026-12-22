"""Small offline comparison. All ink is extracted from the two original colour TIFFs."""
from pathlib import Path
import base64,collections,csv,hashlib,subprocess,tempfile
P=Path(__file__).resolve().parent
A=P.parents[1]
def read(f):
    with open(f) as stream:
        return list(csv.DictReader(stream,delimiter='\t'))
def save(fn,rows):
    with open(P/fn,'w') as stream:
        out=csv.DictWriter(stream,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
def sha(f):
    with open(f,'rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()
scans={int(s['order']):s for s in read(A/'grounding/sources.tsv') if s['order'] in ('160','203')}
for scan,s in scans.items():
    f=P/'..'/s['file']
    assert sha(f)==s['sha256']
    s['file']='../'+s['file']
save('sources.tsv',list(scans.values()))
guide=A/'dictionary/10-review/visual'
catalogues={r['ink']:r for g in ('g3','g7') for r in read(guide/g/'catalogue.tsv')}
matches=[s for s in read(A/'sign-families/occurrences.tsv') if s['kind']=='whole']
print(collections.Counter((s['tall'],catalogues.get(s['ink'].split()[2],{}).get('code','untagged')) for s in matches))
refs={s['ink']:s for s in read(P/'../crossings/labels.tsv')+read(guide/'g3/examples.tsv')}
refs['160001001']=catalogues['160001001']
rows=[]
def photo(ink,w,h,aside=0):
    scan=160 if ink=='160001001' else 203
    box=[int(refs[ink][key]) for key in ('left','top','right','bottom')]
    x,y,r,b=box
    ratio=max((r-x+12)/w,(b-y+12)/h)
    cw,ch=round(w*ratio),round(h*ratio)
    cx,cy=(x+r-cw)//2+aside,(y+b-ch)//2
    assert cx<=x and cy<=y and cx+cw>=r and cy+ch>=b
    src=P/scans[scan]['file']
    with tempfile.TemporaryDirectory() as work:
        dest=Path(work)/'crop.png'
        subprocess.run(['vips','crop',str(src),str(dest),*map(str,(cx,cy,cw,ch))],check=True)
        encoded=base64.b64encode(dest.read_bytes()).decode()
        if scan==160:
            (P/'tiers.png').write_bytes(dest.read_bytes())
        rows.append(dict(scan=scan,ink=ink,box=' '.join(map(str,box)),crop_xywh=f'{cx} {cy} {cw} {ch}',sha256=sha(dest)))
    return f'<img src="data:image/png;base64,{encoded}" width="{w}" height="{h}" alt="f{scans[scan]["yale_label"]}, ink {ink}">'
cards=[]
for family,left,right,name in [('■','131149','131046','Two shafts'),('△','131001','131026','One shaft, arm returns'),('◣','131222','203015012','Low bar crosses two shafts')]:
    pair=''
    for loop,ink in enumerate((left,right)):
        code=family+'₁₂'[loop]
        pair+=f'''<div class="tile">{photo(ink,146,116)}<div class="sketch"><span>{code}</span></div><small>{ink}</small></div>'''
    cards+=['<div class="row"><strong>'+name+'</strong>'+pair+'</div>']
more=[]
for ink,label,desc in [
 ('131008','A long arm with a left loop','The upper arm extends about 124 pixels to a filled right end. Its fine lower edge returns past the shaft. The left triangle stays visible. The nearby cups are separate.'),
 ('203029001','A spur with a short arm','The right turn is compact. A dark point projects to the upper left without a secure hollow. The filled right end touches ink above. The uncertainty belongs to the left loop.'),
 ('203013051','One shaft through the bar','The high right branch turns back well above the bar. Only one shaft passes between the cups. This is the reason to keep G6 distinct from the two shafts in G4.'),
 ('203035044','A fork above the crossing','The left tip forks. A clear right loop leads to a short arm. The single shaft crosses a second, lower bar between two cups. This is another G6, with the left loop unresolved.'),
 ('160001001','Two turns share a shaft','Near the top a short arm turns about 34 pixels to the right of the shaft. Lower down a second arm reaches about 226 pixels right. Each returns across the shaft. They could form one elaborate sign or two sharing a stroke. Keep both turns in the record.')]:
    folio='f87v' if ink=='160001001' else 'f115r'
    pic=photo(ink,345,193) if ink=='160001001' else photo(ink,220,122)
    more.append(f'<article>{pic}<div><small>{folio} · {ink}</small><h3>{label}</h3><p>{desc}</p></div></article>')
save('panels.tsv',rows)
(P/'index.html').write_text((P/'template.html').read_text().replace('<!--examples-->',''.join(cards)).replace('<!--further-->',''.join(more)))
