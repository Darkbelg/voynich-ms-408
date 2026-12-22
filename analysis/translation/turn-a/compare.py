"""Publish the separate decisions alongside the current visual book."""
from pathlib import Path
from html import escape
import json,csv,hashlib
P=Path(__file__).resolve().parent
A=P.parents[1]
def read(p):
    with open(p) as f: yield from csv.DictReader(f,delimiter='\t')
def data(p):
    return json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'))
assert hashlib.sha256((P/'initial.tsv').read_bytes()).hexdigest()==(P/'initial.sha256').read_text().split()[0]
key={r['code']:r['symbol'] for r in read(A/'parallel/groups.tsv')}
for k,v in data(A/'parallel/book.js')['variants'].items():
    key[k]=v.get('symbol',key[k[:-1]])
def formatted(codes):
    return '<span>'+''.join(key[c.rstrip('?')] for c in codes)+'</span><small>'+escape(' '.join(codes))+'</small>'
first=list(read(P/'initial.tsv'))
src={z['detail']:z for z in read(P/'sources.tsv')}
want={int(w['ink'].split('–')[0]):w for w in first}
out=['''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Comparing the order on f44v and f114v</title><link rel="stylesheet" href="../../font/forms.css"><style>
body{max-width:1080px;margin:2em auto;padding:0 12px;color:#213b33;background:#f8f6f0;font:16px/1.5 system-ui}a{color:#1e635c}h1,h2{font-family:Georgia}img{width:100%;margin-top:.7em}span{font:46px/1 'MS 408 Forms',serif;text-rendering:geometricPrecision}small,span{display:block}td,th{padding:.35em;border-bottom:1px solid #c1beb4;text-align:left}table{width:100%;font-size:15px}section{overflow:auto}td:first-child{min-width:120px}td:last-child{min-width:220px}
</style><h1>Comparing the order on f44v and f114v</h1>
<p>Each row preserves my first judgment alongside the current reading. G13 is expanded. The final question mark qualifies my choice. The drawings are comparison aids. Click a photograph for the surrounding lines.</p>''']
book=data(A/'reading-book/readings.js')
seen=[]
for n,line,prefix in [(88,11,'f44v'),(202,16,'f114v-upper'),(202,39,'f114v-lower')]:
    p=book['pages'][n-1]
    source=src[prefix+'.png']
    assert p['scan']==n and (P/source['tiff']).is_file()
    out.append(f'''<h2>f{source['folio']} · scan {n} · reading line {line}</h2><a href="{source['tiff']}">Original TIFF</a> · <a href="{source['yale']}">Yale</a> · <a href="{prefix}-detail-native.png">Native pixels</a>
    <a href="{prefix}.png"><img src="{prefix}-detail.png" alt="Photograph of f{source['folio']}, line {line}"></a><section><table><tr><th>Ink</th><th>First judgment</th><th>Current book</th><th>Observation</th></tr>''')
    for num,kind,gs in p['lines']:
        if num!=line or kind!='line': continue
        for g in gs:
            ink=g[5][0][0]
            if ink not in want:continue
            w=want[ink]
            seq=[m[2] or m[1] for m in g[5]]
            seen.append(ink)
            assert not any(m[4] for m in g[5])
            out.append(f'''<tr><td><a href="../../reading-book/index.html#{n}/{ink}/0">{w['ink']}</a><small>{w['box']}</small></td>
            <td>{formatted(w['first_read'].split())}</td><td>{formatted(seq)}</td><td>{escape(w['evidence'])}</td></tr>''')
    out.append('</table></section>')
assert sorted(seen)==sorted(want)
(P/'index.html').write_text('\n'.join(out)+'\n')
