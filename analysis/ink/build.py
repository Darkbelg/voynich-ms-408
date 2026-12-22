"""Rebuild with Python 3 and Pillow. Use the local Yale TIFFs, index.csv and the supplied text excerpts."""
import base64, csv, io, json
from pathlib import Path
from PIL import Image

here = Path(__file__).resolve().parent
root = here.parents[1]
windows = json.loads((here / 'windows.json').read_text())
texts = json.loads((here / 'readings.json').read_text())
with (root / 'index.csv').open(encoding='utf-8-sig') as f:
    files = {r['file'].split('_')[1]:r for r in csv.DictReader(f) if r['file'].count('_')==2}
pages, rows = [], []
for s in (here / 'notes.txt').read_text().splitlines():
    if not s or s.startswith('#'):
        continue
    if s.startswith('@'):
        key, group, title, loci = s[1:].split('|')
        x,y,r,b = windows[key]
        source = files[key]
        with Image.open(root/source['file']) as im:
            assert 0<=x<r<=im.width and 0<=y<b<=im.height
            buf=io.BytesIO()
            im.crop((x,y,r,b)).save(buf, 'PNG')
        reads={l:texts[key+'.'+l] for l in loci.split()}
        page = dict(id=key,group=group,title=title,source=source['image_id'],left=x,top=y,w=r-x,h=b-y,
                    readings=reads,marks=[],src='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode())
        pages.append(page)
    else:
        rect,form,note=s.split('|')
        a,c,w,h=map(int,rect.split())
        assert 0<=a<a+w<=r-x and 0<=c<c+h<=b-y,(key,rect)
        page['marks'].append([a,c,w,h,form,note])
        rows.append(dict(folio='f'+key,sample=group,window_lines=loci,detail=len(page['marks']),
                         form=form,observation=note,left=a+x,top=c+y,width=w,height=h,
                         image=source['file'],yale=source['yale_original_url']))
assert len(pages)==len(windows)
with (here/'observations.csv').open('w',newline='') as f:
    out=csv.DictWriter(f,fieldnames=rows[0])
    out.writeheader()
    out.writerows(rows)
html=(here/'viewer.html').read_text().replace('/*DATA*/[]',json.dumps(pages,ensure_ascii=False).replace('</','<\\/'))
(root/'Ink in MS 408.html').write_text(html)
print(len(pages),'folios,',len(rows),'observations,',len(html),'characters')
