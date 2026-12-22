"""One-time register of the 19 December 2026 acquisitions. Do not refresh hashes during builds."""
from pathlib import Path
import csv
from PIL import Image
from sky_scans import frames
from build import sha
gh='https://adore.ugent.be/IIIF/manifests/archive.ugent.be:5370355C-E414-11E2-B312-68C997481370'
va='https://digi.vatlib.it/iiif/MSS_Vat.lat.4082/manifest.json'
pal='https://ptolemaeus.badw.de/'
author='David Juste, Ptolemaeus Arabus et Latinus'
lib={'padua':'Biblioteca Apostolica Vaticana','ghent':'Ghent University Library','research':'Wellcome Collection, London'}
for case,extra in {
    'padua':[('vat.html',pal+'ms/596',author,'MS 596, 22 December 2024'),('work.html',pal+'work/176',author,'Work C.3.5, 28 September 2025'),('vat.json',va,lib['padua'],'IIIF v2 Vat. lat. 4082, 721 canvases')],
    'ghent':[('ghent.html',pal+'ms/358',author,'MS 358, 15 June 2025'),('ghent.json',gh,lib['ghent'],'IIIF v3 BHSL.HS.0005, 219 canvases')],
    'research':[('MS11.pdf','https://iiif.wellcomecollection.org/pdf/b19684538',lib['research'],'MS.11, PDF 1.3, title + 127 images, discovery only'),('ms11.json','https://api.wellcomecollection.org/catalogue/v2/works/ab58bvpr?include=production,identifiers,notes,items,languages',lib['research'],'MS.11, catalogue v2, discovery only'),('wc.json','https://iiif.wellcomecollection.org/presentation/v2/b19684538',lib['research'],'MS.11, IIIF v2, discovery only')]
}.items():
    base=Path('research') if case=='research' else Path('cases')/case
    register=base/'sources.tsv'
    if register.exists() and 'MS11.pdf' in register.read_text(): continue
    header=not register.exists()
    with register.open('a' if case=='research' else 'x') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        if header:w.writerow('path url institution retrieved version sha256'.split())
        for i,label,path,urls in frames(case):
            with Image.open(path) as im: dim='%s × %s'%im.size
            extra.append((path.name,urls[0],lib[case],f"{'Vat. lat. 4082' if case=='padua' else 'BHSL.HS.0005'}, canvas {i}, {label}, {dim}"))
        for name,url,who,what in extra:
            path=Path('originals')/name
            w.writerow([path,url,who,'2026-12-19',what,sha(base/path)])
