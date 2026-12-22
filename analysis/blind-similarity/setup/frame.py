from pathlib import Path
import csv,re,collections,hashlib
from PIL import Image,ImageDraw
R=Path('../..')
D=Path('setup')
header=R/'analysis/bouchard-overlap/originals/voynich_20261028/data/ZL3b-n.txt'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
idx={r['yale_label']:r for r in csv.DictReader(open(R/'index.csv'))}
def write(path,rows):
    with open(path,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
sheets=collections.defaultdict(list)
for l,line in enumerate(header.read_text(encoding="latin1").splitlines(),1):
    m=re.match('^<f([0-9]+)r>',line)
    if not m:continue
    a=dict(re.findall('[$](.)=(.)',line))
    if a['Q'] not in 'ABCDEFG': continue
    n=int(m[1]);t=idx[m[1]+'r']
    sheets[a['Q']+a['B']].append(dict(folio=n,scan=t['order'],sheet=a['Q']+a['B'],hand=a.get('H'),genre=a.get('I'),ZL_header=l))
rows=[]; eligible=[]
for sheet,S in sheets.items():
    reason='candidate'
    if len(S)!=2:reason='incomplete sheet'
    elif any(r['hand']!='1' or r['genre']!='H' for r in S):reason='other hand or section on at least one recto'
    elif any(r['folio'] in (14,18,23,30,54) for r in S):reason='prior example or mate'
    for r in S:
        r['reason']=reason;rows.append(r)
        if reason=='candidate':eligible.append(r)
write(D/'frame.csv',sorted(rows,key=lambda x:x['folio']))
print('candidate count',len(eligible),[r['folio'] for r in eligible])
canvas=Image.new('RGB',(6*248,((len(eligible)+5)//6)*350),'white')
for j,t in enumerate(eligible):
    rec=idx[str(t['folio'])+'r'];path=R/rec['file']
    assert sha(path)==rec['sha256']
    with Image.open(path) as im:
        im=im.convert('RGB'); im.thumbnail((244,322)); x,y=j%6*248,j//6*350
        canvas.paste(im,(x,y+21));ImageDraw.Draw(canvas).text((x+4,y+3),f"{t['sheet']}  {t['folio']}r  ·  scan {t['scan']}",fill='black')
canvas.save(D/'frame.jpg',quality=90)
