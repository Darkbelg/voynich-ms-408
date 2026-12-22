"""Publish paired literal Yale details for all 58 openings in the line join test."""
from base64 import b64encode
from hashlib import sha256
from pathlib import Path
from html import escape
import json
import subprocess
import tempfile
from positions import A, HERE, rows, records
from row_controls import data, assess

sources={int(r['order']):r for r in rows(A/'grounding/sources.tsv')}
scans=sorted({int(r['scan']) for r in data})
lines={(s,n):line for s,n,k,line in records() if k=='line' and s in scans}
from csv import DictReader
from collections import defaultdict
panels=defaultdict(list)
with (A.parent/'inventory/panels.csv').open() as f:
    for r in DictReader(f):
        panels[int(r['scan'])].append(r['panel'])
forms={}
out=subprocess.check_output(['node',A/'parallel/inventory.cjs','--mode','forms',*map(str,scans)])
for raw in out.splitlines():
    m=json.loads(raw)
    forms[str(m['id'])]='?' if m['tentative'] else escape(m.get('formToken') or m['token'])
for s in scans:
    src=sources[s]
    assert sha256((A/'grounding'/src['file']).read_bytes()).hexdigest()==src['sha256']
selected=assess([r['answer']=='G87' for r in data])['secondlast',3]
assert len(selected)==28 and all(selected.values())


def photo(s,mm,side):
    src=sources[s]
    x=max(0,min(m[4][0] for m in mm)-8)
    y=max(0,min(m[4][1] for m in mm)-9)
    w=min(int(src['width']),max(m[4][2] for m in mm)+8)-x
    h=min(int(src['height']),max(m[4][3] for m in mm)+9)-y
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'strip.png'
        subprocess.run(['vips','crop',A/'grounding'/src['file'],path,str(x),str(y),str(w),str(h)],check=True)
        im=b64encode(path.read_bytes()).decode()
    token=[forms[m[1]] for m in mm]
    j=len(token)-2 if side=='end' else 1
    token[j]=f'<mark>{token[j]}</mark>'
    a,b=mm[0][1],mm[-1][1]
    return (f'<a href="../../reading-book/index.html#{s}/{mm[j][1]}/0" title="Ink {a}–{b} · crop {x} {y} {w} {h}">'
            f'<small>{"End of previous line" if side=="end" else "Opening of this line"}</small>'
            f'<img alt="Scan {s}, ink {a} to {b}" src="data:image/png;base64,{im}">'
            f'<span class="forms">{"".join(token)}</span></a>')


def card(i,r):
    s,n=int(r['scan']),int(r['row'])
    if r['panel']=='0':
        folio='f'+sources[s]['yale_label']
    else:
        folio='f'+panels[s][int(r['panel'])-1]
    prev=lines[s,n-1][-4:] if r['previous'] else []
    line=lines[s,n][:4]
    assert line[1][1]==r['ink'] and (not prev or prev[-1][1]==r['previous'])
    left=photo(s,prev,'end') if prev else '<div>No preceding line on this panel</div>'
    right=photo(s,line,'start')
    step='ring' if r['answer']=='G87' else 'short leg'
    status='Selected · ring' if i in selected else 'Outside subset · '+step
    result='hit' if r['prev2']==r['answer'] else 'miss'
    kind={'wrap':'ordinary wrap','entry':'possible new entry','unrated':'layout uncertain','no previous':'first line'}[r['break_type']]
    extra=' · disputed reading' if r['ink']=='92011002' else ''
    return f"""<article id="i{r['ink']}" data-set="{'chosen' if i in selected else 'other'} {result} {'leg' if step!='ring' else 'ring'}">
    <header><strong>{escape(folio)} · line {n}</strong><b>{status}</b></header>
    <div class="strip">{left}{right}</div>
    <footer>{kind} · <a href="../../reading-book/index.html#{s}/{r['ink']}/0">Ink {r['ink']}</a>{extra}
    · <a href="{src_link(s)}">TIFF</a> · <a href="{sources[s]['yale_original_url']}">Yale</a></footer></article>"""


def src_link(s):
    return '../../grounding/'+sources[s]['file']


cards=''.join(card(i,r) for i,r in enumerate(data))
(HERE/'row-test.html').write_text((HERE/'row-template.html').read_text().replace('<!--CARDS-->',cards))
