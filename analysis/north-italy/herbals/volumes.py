"""Retrieve images listed by the catalogue files. Naming follows the 1-based position in each image collection."""
from scans import *
def florence():
 data=json.loads((org/"firenze-manifest.json").read_text())
 return [('firenze/%04d.jpg'%(i+1),c['images'][0]['resource']['@id'],F,"MS 106, "+c['metadata'][0]['value']) for i,c in enumerate(data['sequences'][0]['canvases'])]
def volumes():
 return [iccu('pavia',P),florence(),iccu('marciana',M)]
if __name__=='__main__':
 batches=volumes()
 # Interleave so long image sets do not block access to the others.
 from itertools import zip_longest
 items=[item for row in zip_longest(*batches) for item in row if item is not None]
 # Stop a set if none of its first three records succeeds.
 for batch in batches:
  if not any((org/i[0]).exists() for i in batch[:3]):
   retrieve(batch[:3])
 items=[i for i in items if any(i[2]==batch[0][2] and any((org/j[0]).exists() for j in batch[:3]) for batch in batches)]
 for k in range(0,len(items),64): retrieve(items[k:k+64])
