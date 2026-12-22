"""Reproduce ordinary-colour crops and position mapping after the visual pass."""
import csv, hashlib
from pathlib import Path
from PIL import Image
here=Path(__file__).resolve().parent
repo=here.parents[2]
path=repo/'images/191_107r_1006262.tif'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='e185a3362834a6f67ffccc358b76230ff494859b3c691a7d66b4550e61915d7d'
with Image.open(path) as im:
 for name,b in {'ends':(1600,843,2440,1390),'margin':(160,805,1090,1500),'rows':(160,805,2450,1490)}.items():
  im.crop(b).save(here/(name+'.png'))
d=repo/'analysis/dictionary/10-review/visual/symbols/current'
def data(name):
 with (d/(name+'.tsv')).open() as f:
  for row in csv.DictReader(f,delimiter='\t'):
   if row['scan']=='191': yield row
segments={13:'opening',14:'A',15:'B',16:'C',17:'short after C',18:'D',19:'E',20:'short after E',21:'following'}
runs={r['word']:r for r in data('words') if int(r['segment']) in segments and (r['before']=='start' or r['after']=='end' or (int(r['segment']) in (14,15,16,18,19) and int(r['box'].split()[2])>1780))}
with (here/'positions.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 keys=['ink','aliases','part','box','code','variant','slants','return_variant','contact','tentative','word']
 w.writerow(['view']+keys+['before_run','after_run'])
 for r in data('locations'):
  if r['word'] in runs:
   run=runs[r['word']]
   w.writerow([segments[int(r['segment'])]]+[r[k] for k in keys]+[run['before'],run['after']])
