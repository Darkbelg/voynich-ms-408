from sample import *
from pathlib import Path
src=Path('../bouchard-overlap')
archive={r['local_path']:r for r in read(src/'sources.csv')}
pg={r['folio']:r for r in read('keys/pages.csv')}
entries=[]; rows=[]
def source(path,url,institution,date,revision,checksum):
    entries.append(dict(path=path,original_url=url,institution=institution,retrieval_date=date,version=revision,sha256=checksum,accessed='2026-12-17'))
source('../../manifest.json','https://collections.library.yale.edu/manifests/2002046','Yale University Library','unknown','IIIF manifest 2002046',sha('../../manifest.json'))
for r in read('setup/frame.csv'):
    if r['reason']!='candidate': continue
    n=r['folio'];rec=index[n+'r']
    f='../../'+rec['file'];url=rec['yale_original_url']
    source(f,url,'Yale University Library, Beinecke MS 408','unknown','image '+rec['image_id'],rec['sha256'])
    def fmt(keys):
        return ', '.join(pg[n][k] for k in keys.split())
    a=fmt('pl pt pr pb') if n in pg else 'Excluded'
    b=fmt('tx ty tr tb') if n in pg else 'Excluded'
    rows.append(f"| f{n}r | {r['sheet']} | {a} | {b} | [TIFF]({f}) · [Yale]({url}) |")
reports=[
('voynich_20261028/data/ZL3b-n.txt','Zandbergen and Landini, 3b, 13 May 2025','1–5 and the header lines in frame.csv'),
('voynich_20261028/data/IVTFF_format.txt','R. Zandbergen, IVTFF, issue 2.0.2','672–692'),
('research/2026-11-18-mots-et-dessins/RAPPORT.md','Plants versus baths','3–14'),
('research/2026-11-18-mots-et-dessins/prose/CLE.json','Held-out plant and bath leaves','1–38'),
('research/2026-11-18-deux-legendes-botaniques/RAPPORT.md','Two similar inscriptions','3–9'),
('research/2026-11-18-racines-fourchues/RAPPORT.md','Forked roots','3–21'),
('research/2026-11-17-plantes-repetees/RAPPORT.md','Labels and page retrieval','3–9'),
('research/2026-11-18-du-dessin-au-paragraphe/RAPPORT.md','Fragments and paragraphs','3–10'),
('research/2026-11-18-formule-et-nom/dessins/RAPPORT.md','Label repetitions including f24r','3–10'),
('research/2026-11-18-opcheor-suite/f52/fleurs/RAPPORT.md','Prior exposure including f28r in a flower test','3–16'),
('research/2026-12-15-formes-et-legendes/RAPPORT.md','Label distinctiveness','1–9')]
provenance=[]
for fn,label,where in reports:
    r=archive['originals/'+fn]
    path=str(src/r['local_path'])
    assert sha(path)==r['sha256']
    source(path,r['original_url'],r['publisher'],r['retrieval_date'],r['commit'],r['sha256'])
    provenance.append(f"- {label}, lines {where}. [Offline]({path}) · [GitHub]({r['original_url']}#L{where.split('–')[0]})")
write('sources.csv',entries)
Path('sources.md').write_text('''# Evidence and coordinates

All sources already existed offline. The [source register](sources.csv) contains URLs, local paths relative to this directory, provider, known retrieval dates, versions and SHA-256. For Yale, 17 December 2026 is the date of local verification. Original acquisition dates and any revisions before that were not recorded. The [library record](https://collections.library.yale.edu/catalog/2002046) corresponds to the [local IIIF manifest](../../manifest.json) ([original](https://collections.library.yale.edu/manifests/2002046)) and [local index](../../index.csv). No fresh download was needed.

## Candidate rectos

[Sampling audit](setup/frame.csv) · [full pages at reduced size](setup/frame.jpg) · [exclusions and cut notes](setup/boxes.csv) · [decoding key](keys/pages.csv). Each rectangle is left, top, right, bottom from the upper left of the original TIFF, in pixels. Right and bottom are exclusive. Sheet IDs concatenate the gathering and folded-sheet tags. The two leaves of a sheet supply two rectos, not two views of the same drawing.

| Page | Sheet | Lower drawing | Opening writing | Scans |
|---|---|---|---|---|
'''+'\n'.join(rows)+'''

## Prior work and page metadata

The [repository archive](../bouchard-overlap/sources.csv) fixes the versions below at commit 816e49d80f5451d258511b551060feb070ea9d41. We used the first two files for page tags and their definitions. The reports are comparisons with earlier work. They supplied no similarity votes. Their dates are repository labels.

'''+'\n'.join(provenance)+'\n')
