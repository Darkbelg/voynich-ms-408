"""Bundle the index and its illustrations in a single HTML file on macOS."""
import base64
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
script = (here / 'entries.js').read_text()
items = json.loads(script[len('const entries = '):-2])
examples = [e for item in items for e in item['examples']]
details = {e['boxImage']['src'] for e in examples}
all_images = details | {e['contextImage']['src'] for e in examples}

def embed(src):
    path = here / src
    if src in details:
        mime = 'png'
    else:
        mime = 'jpeg'
        target = Path(temp) / (path.stem + '.jpg')
        subprocess.run(['sips','-s','format','jpeg',str(path),'--out',str(target)],
                       check=True,stdout=subprocess.DEVNULL)
        path = target
    return src, 'data:image/' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode()

with TemporaryDirectory() as temp, ThreadPoolExecutor(max_workers=4) as pool:
    media = dict(pool.map(embed, sorted(all_images)))
template = (here / 'index.html').read_text()
marker = '<script src="entries.js"></script>'
assert marker in template
inline = script.replace('</', '<\\/') + 'window.plates=' + json.dumps(media) + ';'
(here / 'dictionary.html').write_text(template.replace(marker, '<script>' + inline + '</script>'))
