"""Read the independent observations. Map contact-sheet points back to the Yale scans."""
from verify import *
from collections import Counter
import os

def table(name, rows):
    with open(HERE/name,'w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def mapped(k,x,y):
    # Reconstruct the paste origin and rounded dimensions on the sheet.
    j=check.index(k)%9
    a,b,c,d=plants[k]['box']
    im=Image.new('L',(c-a,d-b))
    im.thumbnail((461,461))
    u=465*(j%3)+(465-im.width)//2
    v=483*(j//3)+18+(465-im.height)//2
    return round(a+(x-u)*(c-a)/im.width),round(b+(y-v)*(d-b)/im.height)

review={}
for fn in ['checks.txt','details.txt']:
    seen=set()
    for line in (HERE/fn).read_text().splitlines():
        num,count,grade,form,x,y,note=line.split(' ',6)
        k,x,y=map(int,(num,x,y))
        assert k not in seen
        seen.add(k)
        a,b,c,d=plants[k]['box']
        if fn=='checks.txt': x,y=mapped(k,x,y)
        else: x,y=a+x,b+y
        assert a<=x<c and b<=y<d,(line,x,y,a,b,c,d)
        review[k]=count,grade,form,x,y,note
scans=sorted({r['scan'] for r in plants.values()})
with open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv') as f:
    provenance={int(r['order']):r for r in csv.DictReader(f)}
source=[]
for scan in scans:
    r=provenance[scan]
    assert all(r[key]==val for key,val in index[scan].items())
    assert hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()==r['sha256']
    source.append(dict(scan=scan,source=r['institution'],retrieved=r['retrieved'],image_id=r['image_id'],local='../../../'+r['file'],yale=r['yale_original_url'],sha256=r['sha256']))
table('sources.tsv',source)
rows=[]
codes=dict(b='branch',l='cut',s='single',r='stock',c='crown')
for k,r in plants.items():
    scan=r['scan']
    code,initial=observations[k]
    if k in review: n,g,f,x,y,note=review[k]
    else: n,g,f,x,y,note='','C',codes[code],'','',initial
    view='../../herbal-index/views/'+r['id']+'.jpg'
    assert (HERE/view).exists()
    rows.append(dict(id=r['id'],folio=r['folio'],scan=scan,box=','.join(map(str,r['box'])),count=n if g!='C' else '',strength={'A':'clear','B':'possible','C':'reject'}[g],geometry=f,x=x,y=y,rejected_count=n if g=='C' else '',notes=note,source_view='native' if k in detail else 'TIFF' if k in check+extra else 'view',crop=view,local='../../../'+index[scan]['file'],yale=index[scan]['yale_original_url']))
assert len(rows)==len(set(r['id'] for r in rows))==238
table('counts.tsv',rows)
print(Counter(r['source_view'] for r in rows))
print(Counter(r['strength'] for r in rows))
for grade in ['clear','possible']:
    for n in '234567':
        results=[(r['id'],r['geometry'],r['x'],r['y']) for r in rows if r['count']==n and r['strength']==grade]
        if results:print(grade,n,len(results),results)
from html import escape
parts=['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Blade junctions in the ingredient drawings</title>
<style>body{background:#f8f6f1;color:#242b28;margin:2em auto;padding:0 1em;max-width:84rem;font:1rem/1.45 system-ui}h1,h2{font-family:Georgia,serif}section{display:grid;grid-template-columns:repeat(auto-fill,minmax(18rem,1fr));gap:1em}article{padding:1em;background:white;border-top:3px solid #6f8265}a{color:#264c66}img{width:100%;height:19rem;object-fit:contain}h3{margin:0 0 .45rem;font-weight:600}small{display:block;color:#444}p{max-width:64em}</style>
<h1>Blade junctions in the ingredient drawings</h1>
<p>One example per drawing, in F order within each section. The counts apply to a junction. A pair along a continuing stem differs from a pair at its tip. Open the picture to see the crop. Coordinates locate the junction or doubtful division on the original scan.</p>
<p><a href="counts.tsv">All 238 records</a> · <a href="sources.tsv">Sources</a> · <a href="README.md">Methods</a></p>''']
for grade,title in [('clear','Clear junctions'),('possible','Possible junctions'),('reject','Selected exclusions')]:
    parts.append(f'<h2>{title}</h2><section>')
    for r in rows:
        if r['strength']!=grade or grade=='reject' and not r['rejected_count']:continue
        n=r['count']+' '+r['geometry'] if grade!='reject' else 'excluded'
        parts.append(f'''<article id="{r['id']}"><h3>{r['id']} · {r['folio']} · {n}</h3>
<a href="{r['crop']}"><img loading="lazy" src="{r['crop']}" alt="Drawing {r['id']}"></a>
<small>Scan {r['scan']} · x {r['x']} · y {r['y']} · <a href="{r['local']}">TIFF</a> · <a href="{r['yale']}">Yale</a></small>
<p>{escape(r['notes'])}</p></article>''')
    parts.append('</section>')
(HERE/'index.html').write_text('\n'.join(parts)+'\n')
