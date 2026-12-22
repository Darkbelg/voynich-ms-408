from pathlib import Path
import re,csv
from PIL import Image
D=Path(__file__).resolve().parent
def read(name):
    with (D/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
for f in ['first.md','README.md','index.html']:
    text=(D/f).read_text()
    for a,b in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',text):
        path=(a+b).split('#')[0]
        assert path.startswith('https://') or (D/path).exists(),(f,path)
    if f=='index.html':
        for name in re.findall(r'data-id="([^"]+)"',text):assert f'<g id="{name}"' in text
    for target in re.findall('index.html#(i[0-9]+)',text):
        assert f'id="{target}"' in (D/'index.html').read_text()
arches=read('arches');marks=read('traces')
assert len(arches)==58 and len(marks)==66
assert all((int(r['arch'])%2==1)==(r['traces']=='0') for r in arches)
assert [sum(int(a['sector'])==i for a in marks) for i in range(1,7)]==[12,10,15,11,9,9]
assert [sum(int(a['sector'])==i for a in read('ink')) for i in range(1,7)]==[6,5,6,5,6,5]
for d in read('sensitivity'):
    if int(d['sector']) in (3,5):assert d['minimum']==d['maximum']
with Image.open(D/'centre.png') as im, Image.open(D/'trace-review.png') as gallery:
    for m in marks:
        assert im.getpixel((int(m['x'])-3557,int(m['y'])-1213))==gallery.getpixel((int(m['grid_x']),int(m['grid_y'])))
print('Checked coordinates, counts, references and controls.')
