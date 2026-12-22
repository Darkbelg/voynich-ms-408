from PIL import Image
from pathlib import Path
import csv,hashlib
base=Path('..')
rows=list(csv.DictReader(open('../pilot.csv')))
def digest(p):
    with open(p,'rb') as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
        return h.hexdigest()
sources=['# Offline evidence • 17 December 2026','','Yale University Library, Beinecke MS 408. [Shared register](../pilot.csv) gives file dates from local metadata (all 2026-12-17), panel bounds and hashes for both derivatives. No independent retrieval log. Each detail array matches the TIFF crop pixel for pixel. Upper left origin, right and bottom exclusive. JPEGs for orientation only.','','|ID|Folio, local TIFF and Yale download|TIFF SHA-256|Detail, overview|','|---|---|---|---|']
for r in rows:
    id=r['id']
    src,p,o=[base/r[k] for k in ('source','context','overview')]
    for file,k in zip((src,p,o),('sha256','context_sha256','overview_sha256')): assert digest(file)==r[k],id
    x,y,a,b=[int(r['crop_'+k]) for k in ('x0','y0','x1','y1')]
    with Image.open(src) as orig,Image.open(p) as png:
        assert png.size==(a-x,b-y) and orig.crop((x,y,a,b)).tobytes()==png.tobytes()
    print(id,a-x,b-y,flush=True)
    sources.append(f"|{id}|[{r['folio_or_panel']}]({src}) · [Yale {r['yale_id']}]({r['url']})|`{r['sha256']}`|[PNG]({p}) · [JPEG]({o})|")
Path('sources.md').write_text('\n'.join(sources)+'\n')
for batch in 'ABCDE':
    with open(f'readers/{batch}.txt','w') as f:
        print("""Look only at your assigned unmarked images in analysis/ink-pilot/passages/, <ID>-page.jpg for orientation and <ID>.png for detail. Take them one passage at a time in the assigned order. Do not look up any other material. No other agents. If you recognize material say so, without importing readings. You share the workspace. Write only your assigned new notes file.
Trace the visible writing through the WHOLE central box of each PNG, with surroundings in view. Follow each local row or arc, including partial ones. Where could a stretch be divided differently? Describe visible shapes, contacts, intervening gaps, overlaps and separated comparisons, checking nearby rows. Keep rival divisions, unclear contacts, faint strokes and any uncertainties. No presumed units, characters, language, reading direction or pen order. Distinguish empty/drawing from unexamined. Log each row or sector with approximate original TIFF box, then localize specific comparisons or ambiguous joins by tighter original x ranges or boxes. Use the passage IDs and your reader ID. Keep notes concise and concrete. Defer whenever unsure.
Coordinates zero-based, upper left, right and bottom exclusive. PNG has 1:1 original pixels. Add offset to PNG positions to get original coordinates. Check displayed scale against PNG dimensions before estimating.
ID PNG_size offset central_PNG_box central_TIFF_box""",file=f)
        for r in rows:
            if r['id'][0]!=batch: continue
            t,c=[[int(r[prefix+k]) for k in ('x0','y0','x1','y1')] for prefix in ('','crop_')]
            print(r['id'],(c[2]-c[0],c[3]-c[1]),tuple(c[:2]),tuple(v-c[i%2] for i,v in enumerate(t)),tuple(t),file=f)
