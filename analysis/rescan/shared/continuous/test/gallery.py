"""Static reader record with original coordinates, source links and late tip judgments."""
from pathlib import Path
import csv
from html import escape
D=Path(__file__).resolve().parent
def table(file):
    with open(D/file) as f:return list(csv.DictReader(f,delimiter='\t'))
sources={r['scan']:r for r in table('../../sources.tsv')}
h={r['ink'].split()[0]:r for r in table('../hits.tsv')}
data=table('review.tsv')
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>96 readings · MS 408</title><link rel="stylesheet" href="../../../../font/forms.css">
<style>body{margin:auto;max-width:1070px;padding:24px;color:#213e35;background:#faf8f1;font:16px/1.5 system-ui,sans-serif}
a{color:inherit}h1,h2,h3{font:400 2rem Georgia}h1{font-size:2.6rem}h3{font-size:1.25rem;margin:.5em 0}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,370px),1fr));gap:22px}
article{border-top:1px solid #c8c0ab;padding-top:10px}article p{font-size:15px;margin:6px 0}
img{display:block;width:100%;object-fit:contain;max-height:230px}small{display:block}strong{color:#8f3919}nav{display:flex;gap:14px;flex-wrap:wrap}</style>
<a href="index.html">← Tests of the two forms</a><h1>Reading the cups</h1>
<p>Each reader saw 16 details without the book’s answer. The left tip belongs to the tall pair. Count the cups between the tall pair and the next ring. “Barred” means the first two cups share a top. Each photograph links to the original detail. The reading applies to the cups alone.</p>''']
names={'three barred':'Three with a bar','two free':'Two without a bar','three free':'Three without a bar','one':'One cup','two barred':'Two with a bar'}
out.append('<nav>'+''.join('<a href="#set%d">%s</a>'%(i,label) for i,label in enumerate(names.values()))+'</nav>')
for i,(kind,label) in enumerate(names.items()):
    sample=[r for r in data if r['book']==kind]
    sample.sort(key=lambda r:(r['agreement']=='yes',int(r['scan']),int(r['first'])))
    out.append(f'<h2 id="set{i}">{label} · {len(sample)}</h2><main>')
    for r in sample:
        n=r['scan'];ink=r['first'];s=sources[n];m=h.get(ink,{})
        bk=m.get('visual','../../../parallel/index.html#'+n+'/0/'+ink)
        label=m.get('folio','Scan '+n)
        direct='../'+bk
        plate='details/'+ink+'.png'
        assert (D/plate).is_file()
        result={'yes':'Agrees','no':'Different','open':'Open'}[r['agreement']]
        tip={'a':'free','b':'loop','u':'uncertain'}[r['tip']]
        bar={'none':'no bar','12':'first pair barred','?':'bar uncertain','23':'last pair barred'}[r['bar']]
        out.append(f'''<article id="i{ink}"><h3>{label} · <a href="{direct}">{ink}–{r['last']}</a></h3>
<a href="{plate}"><img loading="lazy" src="{plate}" alt="Writing at ink {ink}"></a>
<p><strong>{result}</strong> · {r['feet']} feet · {bar} · {r['strength']} · left tip {tip}</p><p>{escape(r['observation'])}</p>
<small>Reader {r['packet']} · scan {n} · original box {r['coordinates']}</small>
<small><a href="../../../../reading-book/index.html#{n}">Reading book</a> · <a href="../../{s['local']}">Local TIFF</a> · <a href="{s['original']}">Yale</a> · <a href="#set{i}">Top of set</a></small></article>''')
    out.append('</main>')
(D/'gallery.html').write_text('\n'.join(out)+'</html>')

from collections import defaultdict
report={r['first']:r for n in ('adjacent','line','rows1','rows2') for r in table('readers/'+n+'.tsv')}
broad={r['run']:r for r in table('broader.tsv')}
groups=defaultdict(list)
for r in table('rows.tsv'):groups[r['scan'],r['row']].append(r)
parts=[out[0].split('<h1>')[0],'<h1>Two shapes on one row</h1><p>All 17 rows returned by the book for the two common endings. Compare the small cups between the tall pair and the ending. The fresh readers found a contrast in 16 rows. The exception is f. 108r.</p>']
count=0
for (n,l),rs in groups.items():
    s=sources[n]
    obs=[report[r['first']] for r in rs]
    flag=len(set((a['feet'],a['bar']) for a in obs))>1
    tips=any(a['tip']==b['tip']!='u' and a['feet']!=b['feet'] for a in obs for b in obs)
    count+=tips
    print(n,l,flag,tips,[(r['tip'],r['feet']) for r in obs])
    parts.append(f'<h2 id="s{n}-{l}">Scan {n} · line {l}</h2><p><a href="../../../../reading-book/index.html#{n}">Reading book</a> · <a href="../../{s["local"]}">Local scan</a> · <a href="{s["original"]}">Yale</a></p><main>')
    for r,a in zip(rs,obs):
        tip={'a':'free','b':'loop','u':'unclear'}[a['tip']]
        ending=broad[r['run']]['form']
        parts.append(f'''<article><h3><a href="../../../../parallel/index.html#{n}/0/{r["first"]}">{r["first"]}–{r["last"]}</a></h3>
<a href="{r['image']}"><img loading="lazy" src="{r['image']}" alt="Detail at {r['first']}"></a>
<p>Book · {ending}<br>Reader · {a['feet']} feet · bar {a['bar']} · left tip {tip}</p><p>{escape(a['observation'])}</p>
<small>Box {r['coordinates']}</small></article>''')
    parts.append('</main>')
print('Same tip',count)
(D/'same.html').write_text('\n'.join(parts)+'</html>')
