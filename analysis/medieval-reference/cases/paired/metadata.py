"""Recompute the original-file inventory from the local Heidelberg manifest and retrieval log."""
from pathlib import Path
import hashlib,json
from PIL import Image
root=Path('originals')
m=json.loads((root/'manifest.json').read_text())
canvases=m['sequences'][0]['canvases']
doi="10.11588/diglit.518"
assert doi in str(m['metadata']) and len(canvases)==386
rows=[]
def record(name,url,version,source="Heidelberg University Library"):
    p=root/name
    assert p.is_file()
    rows.append([str(p),url,source,"2026-12-19",version,hashlib.sha256(p.read_bytes()).hexdigest()])
record('catalogue.pdf','https://www.ub.uni-heidelberg.de/digi-pdf-katalogisate/sammlung2/werk/pdf/cpg644.pdf','2014-09-01, PDF 1.5, 6 pages','Pamela Kalning, Heidelberg University Library')
record('manifest.json',m['@id'],f'IIIF Presentation 2, DOI {doi}')
log=Path('download.log').read_text().splitlines()
for c in canvases:
    img=c['images'][0]['resource']
    url=img['@id']
    fname=url.split('/')[-1]
    assert f'saved {fname} {url}' in log
    with Image.open(root/fname) as im:
        assert im.size==(c['width'],c['height']) and im.format=='JPEG'
        im.verify()
    record(fname,url,'Cod. Pal. germ. 644, canvas '+c['@id'].split('/')[-1]+', '+c['label'])
    if c['label'] in ['114v','115r']:
        info=c['label']+'-info.json'
        obj=json.loads((root/info).read_text())
        assert (obj['width'],obj['height'])==(c['width'],c['height'])
        assert obj['@id']==img['service']['@id']
        record(info,obj['@id']+'/info.json','IIIF Image API 2, Cod. Pal. germ. 644, '+c['label'])
assert {str(p) for p in root.iterdir()}=={r[0] for r in rows} and len(rows)==390
Path('sources.tsv').write_text('path\turl\tinstitution\tretrieved\tversion\tsha256\n'+''.join('\t'.join(r)+'\n' for r in rows))
