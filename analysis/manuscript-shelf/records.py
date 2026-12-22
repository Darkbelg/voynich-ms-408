"""Preserve the institution or distributor's web record alongside its structured metadata."""
from acquire import run, TRUST, ORIG
from wellcome import wellcome, work
import json,re
TRUST.add('digital.bodleian.ox.ac.uk')
pdfs='ljs419 ljs46 ljs62 ljs475 ljs220 ljs236 ljs449 ljs463 ljs471 cpp_10a_131 cpp_10a_135 cpp_10a_159'.split()
pdfs += 'ljs198 cpp_10a_189 cpp_10a_215 ljs500 ljs468 ljs226 ljs490 ljs57'.split()
from collection import archive_ids
pdfs += archive_ids
oxford=['canon408','bodl130']
def record(book):
    if book in wellcome:
        return work(book)
    if book in oxford:
        m=json.loads((ORIG/book/'manifest.json').read_text())
        return re.search(r'href="([^"]+)"',m['metadata'][0]['value'])[1]
    if book=='sloane4016':
        return 'https://bl.digirati.io/iiif/ark:/81055/vdc_100165172997.0x000001'
    return 'https://archive.org/details/'+book
if __name__=='__main__':run([(b+'/catalogue.html',record(b),55,1) for b in pdfs+oxford],2)
