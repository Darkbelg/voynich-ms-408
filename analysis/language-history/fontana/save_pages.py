"""Preserve Munich's images in manifest order, without processing the scans."""
from pathlib import Path
import json, csv, hashlib, subprocess, concurrent.futures
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image
root=Path(__file__).resolve().parent
def get(row):
    filename,url,who,what=row
    f=root/filename
    f.parent.mkdir(exist_ok=True)
    if not f.is_file():
        temp=f.with_suffix('.part')
        res=subprocess.run(['curl','-fsSL','--retry','2','--max-time','60',url,'-o',str(temp)],capture_output=True)
        if res.returncode:
            return [*row,'',res.stderr.decode().strip()[:175]]
        with Image.open(temp) as im: im.verify()
        temp.rename(f)
    when=datetime.fromtimestamp(f.stat().st_mtime,ZoneInfo('Europe/Brussels')).date().isoformat()
    return [*row,when,hashlib.sha256(f.read_bytes()).hexdigest()]
bsb='Bayerische Staatsbibliothek, München, Cod.icon. 242'
source='Adriana De Miranda, Edizioni Ca’ Foscari, Venezia Arti 33 (2024)'
items=[
('bsb.html','https://www.digitale-sammlungen.de/en/view/bsb00013084',bsb,'viewer'),
('bsb.json','https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00013084/manifest',bsb,'IIIF Presentation 3 manifest'),
('article.html','https://edizionicafoscari.unive.it/en/edizioni/riviste/venezia-arti/2024/1/fine-technology-dialogue-across-the-eastern-medite/',source,'10.30687/VA/2385-2720/2024/01/003'),
('article.pdf','https://edizionicafoscari.unive.it/media/pdf/article/venezia-arti/2024/1/art-10.30687-VA-2385-2720-2024-01-003.pdf',source,'full text and illustrations'),
('cover.png','https://edizionicafoscari.unive.it/media/covers/journals/venezia-arti/2024/1/cover.png',source,'issue cover'),
('facsimile.pdf','https://www.mori.bz.it/Strategia/Fontana%20Bellicorum.pdf','Edoardo Mori after Bayerische Staatsbibliothek','enhanced reproduction 2023-01-25')]
for n,canvas in enumerate(json.loads((root/'bsb.json').read_text())['items'],1):
    img=canvas['items'][0]['items'][0]['body']
    assert img['format']=='image/jpeg' and img['id'].startswith('https://api.digitale-sammlungen.de/')
    items.append((f'originals/{n:03}.jpg',img['id'],bsb,canvas['label']['none'][0]))
with concurrent.futures.ThreadPoolExecutor(4) as pool, (root/'sources.csv').open('w',newline='') as h:
    writer=csv.writer(h)
    writer.writerow(['file','url','creator','reference','retrieved','sha256_or_error'])
    for row in pool.map(get,items):
        writer.writerow(row)
        if not row[-2]:print(row[0],row[-1],flush=True)
print('Finished',len(items))
