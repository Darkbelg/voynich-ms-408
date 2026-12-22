from archive import *
import re,json
manifest=json.loads(Path('originals/paneth/manifest.json').read_text())
batch([('ayer/record.html','https://collections.newberry.org/archive/-2KXJ8ZS7T5ZKN.html','Newberry Library'),
 ('ayer/johnston.html','https://www.histo.cat/sabies/David-Bonjorn','Mark D. Johnston, Essays in Medieval Studies, vol. 1','1984, web republication Histo.cat 2017'),
 ('m355/index.html','https://ica.themorgan.org/manuscript/thumbs/112380',morg),
 ('m873/index.html','https://ica.themorgan.org/manuscript/thumbs/159345',morg),
 ('m355/m355.009ra.jpg','https://ica.themorgan.org/icaimages/3/m355.009ra.jpg',morg),
 ('m355/m355.009va.jpg','https://ica.themorgan.org/icaimages/3/m355.009va.jpg',morg),
 ('m873/m873.001ra.jpg','https://ica.themorgan.org/icaimages/8/m873.001ra.jpg',morg),
 ('m355/corsair.html','https://corsair.themorgan.org/vwebv/holdingsInfo?bibId=112380',morg),
 ('m873/corsair.html','https://corsair.themorgan.org/vwebv/holdingsInfo?bibId=159345',morg)]+
 [(f'paneth/scans/{i:04d}.jpg',manifest['items'][i-1]['rendering'][0]['id'],yale,f'PDF p. {i+1}') for i in [173,683,684,685,686,687,697,1181,1213,1214]])
