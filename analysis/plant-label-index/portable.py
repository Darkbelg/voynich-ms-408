"""Single-file copy for readers outside the project. Original cutouts remain beside the local index."""
from compare import *
from tempfile import TemporaryDirectory
import base64,concurrent.futures,subprocess,json
def thumb(p):
    work=str(Path(temp)/p.name)
    if p.name.endswith('ink.jpg'):
        raw=p.read_bytes()
    else:
        subprocess.run(['sips','-Z','380','-s','formatOptions','72',str(p),'--out',work],check=True,stdout=subprocess.DEVNULL)
        raw=Path(work).read_bytes()
    return str(p),'data:image/jpeg;base64,'+base64.b64encode(raw).decode('ascii')
with TemporaryDirectory() as temp,concurrent.futures.ThreadPoolExecutor(5) as pool:
    thumbs=dict(pool.map(thumb,sorted(Path('views').glob('*.jpg'))))
src=Path('index.html').read_text().replace('<script>','<script>\nconst thumbs='+json.dumps(thumbs)+';\n')
src=src.replace('let src=\'views/\'+id+\'-\'+type+\'.jpg\';','let src=thumbs[\'views/\'+id+\'-\'+type+\'.jpg\'];')
src=src.replace('src="views/\'+d.id+\'-plant.jpg"','src="\'+thumbs[\'views/\'+d.id+\'-plant.jpg\']+\'"')
src=src.replace('Select an image to enlarge it.', 'The reduced images and search work offline. Full scans and source files require the project folder or a Yale link.')
src=src.replace('filter(location.hash','document.addEventListener("click",e=>{const el=e.target.closest(".view");if(!el)return;e.preventDefault();const overlay=document.createElement("dialog");overlay.innerHTML=\'<img style="max-width:100%;width:610px" alt="Selected cutout" src="\'+el.querySelector("img").src+\'"><br>Click to close\';document.body.append(overlay);overlay.onclick=()=>overlay.close();overlay.onclose=()=>overlay.remove();overlay.showModal()});\nfilter(location.hash')
Path('portable.html').write_text(src)
