from pathlib import Path
from PIL import Image

here = Path(__file__).resolve().parent
for label, folio in zip('ABCDEF', (6, 16, 46, 76, 96, 106)):
    source, = (here.parents[1] / 'images').glob(f'*_{folio}r_*.tif')
    with Image.open(source) as scan:
        scan.crop((300, 0, 1900, 900)).save(here / 'windows' / f'{label}.png')
    print(label, source.name)
