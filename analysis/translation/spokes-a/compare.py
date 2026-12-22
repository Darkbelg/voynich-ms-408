"""Align saved judgments and the book at eight fixed beginnings on f67v."""
import csv, json, hashlib, re
from html import escape
from pathlib import Path
from collections import defaultdict

D=Path(__file__).resolve().parent
A=D.parents[1]
C=A/'dictionary/10-review/visual/symbols/current'
def read(p):
    with p.open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def data(p):
    return json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(D/'initial.tsv')==(D/'initial.sha256').read_text().split()[0]
angles=[90,210,228,246,261,285,309,332]
segments=[22,28,29,30,31,32,33,34]
initial={int(r['angle']):r for r in read(D/'initial.tsv')}
keys={r['code']:r['symbol'] for r in read(A/'parallel/groups.tsv')}
for k,v in data(A/'parallel/book.js')['variants'].items():
    keys[k]=v.get('symbol',keys[k[:-1]])
for r in read(C/'key.tsv'):
    if r['code'] in keys:
        assert keys[r['code']]==r['symbol']
locations=defaultdict(list)
for r in read(C/'locations.tsv'):
    if r['scan']=='122' and int(r['segment']) in segments:
        locations[int(r['segment'])].append(r)
words={r['word']:r for r in read(C/'words.tsv') if r['scan']=='122'}
held={r['ink']:r for r in read(C/'held.tsv') if r['scan']=='122'}
book=data(A/'reading-book/readings.js')['pages'][121]
assert book['scan']==122
offset=0
trial=defaultdict(list)
for line,kind,gs in book['lines']:
    for g in gs:
        for m in g[5]:
            if g[1] in segments:
                assert kind=='turned'
                trial[g[1]].append((line,g[0],m,book['evidence'][offset]))
            offset+=1
assert offset==len(book['evidence'])
rows=[]
for angle,seg in zip(angles,segments):
    idx=0
    captured=initial[angle]['forms'].split()
    assert len(captured)==6
    row=locations[seg]
    for i,r in enumerate(row):
        word=words[r['word']]
        n=int(r['slants'])+2 if r['code']=='G13' else 1
        parts=trial[seg][idx:idx+n]
        idx+=n
        for line,w,m,e in parts:
            assert str(w)==r['word'] and str(m[0])==r['ink']
            if n==1:
                assert (m[1],m[2],m[3],m[4])==(r['code'] or '?',r['variant'],int(r['part'] or 0),int(r['tentative']))
                assert ' '.join(map(str,m[5]))==r['box']
        if n>1:
            assert [v[2][1] for v in parts]==['G57']+['G8']*(n-2)+['G9']
        assert (r['status']=='open')==(r['ink'] in held)
        after=word['after'] if i==len(row)-1 or row[i+1]['word']!=r['word'] else ''
        first=captured[i] if i<6 else ''
        base=first.rstrip('?') if first else ''
        if base in ('G3a','G3b','G3u'):
            base='G3'
        same=('yes' if base==r['code'] else 'no') if first else ''
        rows.append(dict(angle=angle,line=line,position=i+1,first=first,base_agrees=same,**r,
                         recorded_after=after,trial_after=e[0],trial_status=e[1],trial_note=e[2]))
    assert idx==len(trial[seg])
with (D/'comparison.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(rows)

def show(codes):
    letters=''.join(keys[c.rstrip('?')] for c in codes)
    return '<span class="forms">'+letters+'</span><small>'+escape(' '.join(codes))+'</small>'
src=next(read(D/'sources.tsv'))
html=['''<!doctype html><html lang="en"><meta charset="utf-8">
<title>Eight openings on f67v</title><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="../../font/forms.css"><style>
body{max-width:970px;background:#faf9f2;color:#233c34;padding:0 12px;margin:2em auto;font:16px/1.5 system-ui}a{color:#165e58}
h1,h2{font-family:Georgia}img{display:block;width:100%;margin:1em auto}img.map{max-width:580px}div{display:flex;flex-wrap:wrap;gap:12px}
article{flex:1;min-width:215px}small,.forms{display:block}.forms{font:48px/1.2 'MS 408 Forms';text-rendering:geometricPrecision}
table{width:100%;font-size:14px}td,th{padding:.35em;border-bottom:1px solid #d5d4cb;text-align:left}section{overflow:auto}
summary{cursor:pointer}h2{border-top:1px solid #c1ceb9;padding-top:1em}
</style><body><h1>Eight openings on f67v</h1>
<p>Scan 122, right panel. The centre lies to the left in each detail. Click the ink for a wider view. The drawings show six positions in order. The table gives recorded divisions after each position. The question marks in my group numbers preserve doubts.</p>''',
f'''<a href="{src['source']}">Local TIFF</a> · <a href="{src['yale']}">Yale</a> · <a href="initial.tsv">First record</a> · <a href="comparison.tsv">Complete rows</a> · <a href="crossing-large.png">246° and 261° enlarged</a>
<a href="overview.png"><img alt="Right panel in ordinary colour" class="map" src="orientation.png"></a>''']
for a in angles:
    sample=[r for r in rows if r['angle']==a][:6]
    v=initial[a]
    n=sample[0]['ink']
    title='East' if a==90 else f'{a}°'
    html.append(f'''<h2 id="a{a}">{title} · segment {sample[0]['segment']} · turned line {sample[0]['line']}</h2>
<a href="../../parallel/index.html#122/2/{n}">Visual book</a> · <a href="../../reading-book/index.html#122/{n}/0">Reading book</a>
<a href="{a:03}.png"><img alt="{title} detail" src="{a:03}-focus.png"></a>
<div><article>First judgment{show(v['forms'].split())}</article><article>Current book{show([r['variant'] or r['code'] for r in sample])}</article></div>
<p>{escape(v['first_judgment'])}</p><p>First gap estimate, {escape(v['gaps'])}.</p>
<details open><summary>Positions and divisions</summary><section><table><tr><th>Ink</th><th>Native box</th><th>Record after</th><th>Trial after</th></tr>''')
    for r in sample:
        html.append(f'''<tr><td><a href="../../parallel/index.html#122/2/{r['ink']}">{r['ink']}</a></td><td>{r['box']}</td><td>{r['recorded_after'] or 'within run'}</td><td>{r['trial_after']} · {r['trial_status']}</td></tr>''')
    html.append('</table></section></details>')
html.append('</body></html>')
page='\n'.join(html)+'\n'
for url in re.findall(r'(?:src|href)="([^"]+)"',page):
    if not url.startswith('https:'):
        assert (D/url.split('#')[0]).is_file(),url
(D/'index.html').write_text(page)
with (D/'reference.sha256').open('w') as f:
    for p in (A/'parallel/groups.tsv', A/'parallel/book.js',A/'reading-book/readings.js',
              *(C/k for k in ('locations.tsv','words.tsv','held.tsv','key.tsv')),
              *(C.parents[1]/'reader-guide'/k for k in ('definitions.tsv','key.png','variants.png')),
              A/'font/forms.css', A/'font/MS408Forms.ttf'):
        f.write(sha(p)+'  '+str(p.relative_to(A.parent))+'\n')
print(len(rows),'locations and parts,',sum(bool(r['first']) for r in rows),'first readings')
print('Different bases',[r['ink'] for r in rows if r['base_agrees']=='no'])
