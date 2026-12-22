"""Publish the nine saved interpretations with their actual prompts and reference views."""
import csv
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

here = Path(__file__).resolve().parent
repo = here.parents[2]
prior = here.parent / 'nine-plants'
with (prior / 'sources.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
specimens = json.loads((here / 'prompts.json').read_text())['specimens']
assert len(rows) == len(specimens) == 9
for r, p in zip(rows, specimens, strict=True):
    assert (r['file'],r['reference']) == (p['file'],p['reference'])
    assert sha256((repo/r['reference']).read_bytes()).hexdigest() == r['reference_sha256']
    assert sha256((repo/r['local']).read_bytes()).hexdigest() == r['original_sha256']
    old = r['png_sha256']
    r['png_sha256'] = sha256((here/r['file']).read_bytes()).hexdigest()
    assert old != r['png_sha256']
assert len({r['png_sha256'] for r in rows}) == 9
with (here/'sources.tsv').open('w') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

def gallery(portable):
    items = []
    for r, p in zip(rows,specimens):
        view = 'drawings/'+Path(r['reference']).name if portable else '../../../'+r['reference']
        links = '' if portable else f"""<a href="../../../{r['local']}">Local TIFF</a>
        <a href="../nine-plants/index.html#{r['id']}">First version and manuscript text</a>"""
        folio = r['folio'] + (' left' if r['id']=='H119' else '')
        items.append(f"""
        <article>
          <a class="open" href="#{r['id']}"><img src="{r['file']}" alt="{r['name']}">
          <div class="caption"><strong>{r['name']}</strong><span>{folio}</span></div></a>
          <template><div class="title"><h2>{r['name']}</h2><span>{folio}</span></div>
          <div class="pair">
          <figure><a href="{view}"><img src="{view}" alt="Drawing on {folio}"></a><figcaption>Yale University Library · MS 408</figcaption></figure>
          <figure><a href="{r['file']}"><img src="{r['file']}" alt="{r['name']}"></a><figcaption>AI interpretation</figcaption></figure>
          </div><p>Prompt &nbsp; “{p['prompt']}”</p>
          <div class="links"><a href="{r['file']}" download>Save image</a><a href="{r['original']}">Yale original</a>{links}</div>
          </template>
        </article>""")
    return (here/'gallery.html.in').read_text().replace('<!--CARDS-->',''.join(items))

(here/'index.html').write_text(gallery(False))
with ZipFile(here.parent/'nine-interpretations.zip', 'w') as z:
    z.writestr('index.html', gallery(True))
    for name in ['prompts.json','sources.tsv']:
        z.write(here/name,name)
    for r in rows:
        z.write(here/r['file'],r['file'])
        z.write(repo/r['reference'],'drawings/'+Path(r['reference']).name)
    assert z.testzip() is None
