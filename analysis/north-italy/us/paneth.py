from archive import *
import json
manifest=json.loads(Path('originals/paneth/manifest.json').read_text())
print(requests.head(manifest['rendering'][0]['id'],timeout=20).headers)
batch([('paneth/yale.html','https://collections.library.yale.edu/catalog/16960307',yale),('paneth/record.xml',manifest['seeAlso'][0]['id'],yale),('paneth/catalogue.json','https://collections.library.yale.edu/catalog/16960307.json',yale),('paneth/volume.pdf',manifest['rendering'][0]['id'],yale)]+[(f'paneth/scans/{i:04d}.jpg',manifest['items'][i-1]['rendering'][0]['id'],yale) for i in [9,169,679,1179,1211]])
