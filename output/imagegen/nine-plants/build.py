"""Rebuild the nine-plant gallery and archive from the repository and saved PNGs."""
import csv, json, hashlib, subprocess, zipfile
from pathlib import Path
from collections import defaultdict

out = Path(__file__).resolve().parent
repo = out.parents[2]
current = repo / 'analysis/dictionary/10-review/visual/symbols/current'
def rows(path, sep='\t'):
    with (repo/path).open(encoding='utf-8-sig') as f:
        yield from csv.DictReader(f, delimiter=sep)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

plants = json.loads((out/'plants.json').read_text())
prompts = json.loads((out/'prompts.json').read_text())['specimens']
views = {r['id']:r for r in rows('analysis/herbal-index/voynich.tsv')}
photos = {r['order']:r for r in rows('index.csv', ',')}
scans = [views['H'+p[0]]['scan'] for p in plants]
words = {int(s)*100000+101 for s in scans} | {16001001}
runs = {int(r['word']):r for r in rows(current/'words.tsv') if int(r['word']) in words}
locations = {int(r['ink']):r for r in rows(current/'locations.tsv') if int(r['word']) in words}
held = {int(r['ink']) for r in rows(current/'held.tsv')}
keys = {r['code'] for r in rows(current/'key.tsv')}
marks = defaultdict(list)
data = subprocess.check_output(['node','analysis/parallel/inventory.cjs','--mode','parts',*scans],cwd=repo)
for mark in map(json.loads, data.splitlines()):
    if mark['word'] in words:
        marks[mark['word']].append(mark)

def opening(word):
    run, ms = runs[word], marks[word]
    assert [m['id'] for m in ms] == list(map(int,run['ink'].split()))
    for m in ms:
        assert (m['code'] or '') == locations[m['id']]['code']
        assert m['code'] in keys if m['code'] else m['id'] in held
    return dict(word=word, box=list(map(int,run['box'].split())), ink=run['ink'],
                forms=''.join((m.get('formToken') or m['token']) if m['code'] else '?' for m in ms),
                groups=' · '.join(m['variant'] or m['code'] or 'Open' for m in ms),
                gap=run['after'].rstrip('^'))

cards=[]
with (out/'sources.tsv').open('w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow('file name taxon selection id folio institution retrieval checked version original local box original_sha256 reference reference_sha256 png_sha256'.split())
    for i, ((id,name,taxon,folio,comparison,note),prompt) in enumerate(zip(plants,prompts,strict=True)):
        ref=views['H'+id]
        s=ref['scan']
        photo=photos[s]
        file=prompt['file']
        assert ref['folio']==folio and 'H'+id+'.jpg' in prompt['reference']
        assert digest(repo/ref['image'])==ref['sha256']==photo['sha256']
        tier='High confidence' if i<6 else 'Original test'
        writer.writerow([file,name,taxon,tier,'H'+id,folio,'Yale University Library, Beinecke MS 408',
                         'original date unknown (existing copy)','2026-12-22','ordinary colour TIFF '+photo['image_id'],
                         ref['url'],ref['image'],ref['box'],ref['sha256'],prompt['reference'],
                         digest(repo/prompt['reference']),digest(out/file)])
        cards.append(dict(id='H'+id,name=name,taxon=taxon,folio=folio,comparison=comparison,note=note,
                          file=file,tier=tier,scan=s,width=photo['width'],height=photo['height'],
                          view=prompt['reference'],source=ref['image'],url=ref['url'],
                          runs=[opening(int(s)*100000+101)]+([opening(16001001)] if id=='119' else [])))
(out/'index.html').write_text((out/'gallery.html.in').read_text().replace('/*PLANTS*/',json.dumps(cards,ensure_ascii=False)))
sheet = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nine plants · MS 408</title>
<style>
body{margin:0 auto;background:#faf9f5;color:#20392f;width:94vw;font:1.55vw/1.3 system-ui}
header,footer,figcaption{display:flex;align-items:baseline;justify-content:space-between}
header{padding:2vw 0 1.5vw}b{font:4vw Georgia}main{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5vw}
figure{margin:0}img{width:100%;display:block}figcaption{margin-top:.55vw}
strong{font:2.45vw Georgia}footer{margin-top:2vw;border-top:1px solid #b9bcae;padding:1.35vw 0 2vw}
a{color:inherit;text-decoration:none}
@page{size:210mm 355mm;margin:4mm}
</style><header><b>Nine plants</b><span>BEINECKE MS 408 &nbsp; / &nbsp; AI RECONSTRUCTIONS</span></header><main>"""
for c in cards:
    sheet += f"""<figure><a href="{c['file']}"><img alt="{c['name']}" src="{c['file']}"></a>
    <figcaption><strong>{c['name']}</strong><span>{c['folio']}{' left' if c['id']=='H119' else ''}</span></figcaption></figure>"""
sheet += """</main><footer><span>First six · High-confidence matches</span>
<span>Last three · Original test plants</span><span>All names provisional</span></footer></html>"""
(out/'sheet.html').write_text(sheet)
with zipfile.ZipFile(out.parent/'nine-plants.zip','w',zipfile.ZIP_STORED) as z:
    for name in [c['file'] for c in cards]+['sources.tsv','prompts.json','plants.json','sheet.html']:
        z.write(out/name,name)
    assert z.testzip() is None
