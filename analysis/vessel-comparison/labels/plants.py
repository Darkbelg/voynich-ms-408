"""Show the existing layout proposals separately from the reviewed picture pairs."""
import base64
import csv
from html import escape
import json
from pathlib import Path

A = Path(__file__).resolve().parents[2]
HERBAL = A/'herbal-index'

def table(path, field):
    with path.open() as f:
        return {r[field]:r for r in csv.DictReader(f, delimiter='\t')}

pictures = table(HERBAL/'voynich.tsv', 'id')
claims = table(A/'claim-review/register/claims.tsv', 'id')
pairs = {
    'F054':('H097','R023','Two fringed root clumps share a slanting runner. The leaves have blunt lobes.'),
    'F061':('H096','R024','A round leaf has fingers down one side. The root falls in three bundles.'),
    'F094':('H134','R025','Compare the arching stem, barbed leaves and hanging red clusters. The root stripes differ.'),
    'F203':('H072','R014','The leaf stalks end inside scalloped blades. A collar of little rings sits over a five-branched root.'),
    'F204':('H001','R015','Look for the smaller hump left of the stem and the arching side branches. The small drawing lacks a flower.'),
    'F205':('H095','R020','The stem sits between two points on one shoulder of the root and three on the other.'),
    'F206':('H062','R021','The flared blue flower, star-shaped leaf and scalloped root cap agree.'),
    'F212':('H033','R018','Root only. The striped swelling and the strand that curls back underneath agree.'),
    'F240':('H034','R022','Compare the open collar, crossing roots and thread-tipped teeth along one side of the leaf.'),
}
for small,(large,claim,_) in pairs.items():
    record=claims[claim]
    assert record['verdict']=='Supported' and all(i in record['subject'] for i in (small,large))

def tile(key):
    r=pictures[key]
    thumb=HERBAL/'thumbs'/f'{key}.jpg'
    assert (HERBAL/'views'/thumb.name).is_file()
    data=base64.b64encode(thumb.read_bytes()).decode()
    return (f'<figure><img alt="{escape(r["features"])}" src="data:image/jpeg;base64,{data}" '
            f'data-large="../../herbal-index/views/{key}.jpg"><figcaption>{key} · '
            f'<a href="../../parallel/index.html#{r["scan"]}" target="_blank" rel="noopener">{r["folio"]}</a>'
            f'</figcaption></figure>')

def panel(v):
    ids=v['drawings'].split()
    matched=[i for i in ids if i in pairs]
    others=[i for i in ids if i not in pairs]
    title=f'Plant drawings · {len(ids)}' if ids else 'Plant drawings · unassigned'
    if matched:
        title+=' · compare '+', '.join(pictures[pairs[i][0]]['folio'] for i in matched)
    body=[f'<details class="botany"><summary>{title}</summary>']
    if ids:
        body.append('<p>'+('Uncertain grouping. ' if v['status']=='uncertain' else '')+escape(v['context'])+'</p>')
    for i in matched:
        h,claim,note=pairs[i]
        body.append(f'<div class="plants pair">{tile(i)}{tile(h)}</div><p>{note} '
                    f'<a target="_blank" rel="noopener" href="../../claim-review/register/index.html#{claim}">Review {claim}</a></p>')
    if others:
        body.append('<div class="plants">'+''.join(map(tile,others))+'</div>')
    if v['vessel']=='V44':
        body.append('<p>The <a href="../../reading-book/index.html#182/182102001/0">same six groups</a> appear between F235 and F236. The position leaves both plants possible.</p>')
    if v['vessel'] in ('V20','V21'):
        body.append('<p>The fourth drawings in the two rows share a <a href="../../claim-review/register/index.html#R039">root design</a>. Compare F083 and F090. The canister inscriptions differ.</p>')
    if v['vessel']=='V38':
        body.append('<p>Both stems reach the writing beside V38. No line joins them to the cylinder. <a href="../../visualize-roots/nightshade/index.html#plants">Compare both plants</a>.</p>')
    for name,alt in json.loads(v['alternatives']).items():
        body.append(f'<details><summary>Alternative · {name.replace("-"," ")} ({len(alt)})</summary>'
                    '<div class="plants">'+''.join(map(tile,alt))+'</div></details>')
    body.append('</details>')
    return ''.join(body)
