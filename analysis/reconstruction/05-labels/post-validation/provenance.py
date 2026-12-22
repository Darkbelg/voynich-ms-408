from prepare import *
from datetime import datetime
import PIL
sources=[]
with open('inputs.sha256','w') as sums:
 for s in sorted(scans):
  r=src[s];f=root/r['file']
  creation=datetime.fromtimestamp(f.stat().st_birthtime).astimezone().isoformat()
  sources.append([s,r['yale_label'],'Yale University Library, Beinecke Rare Book and Manuscript Library','MS 408',r['image_id'],f,r['yale_original_url'],r['bytes'],r['width'],r['height'],r['sha256'],creation,'pre-existing local copy, independent retrieval timestamp unknown','indexed original TIFF, no separate revision supplied'])
  sums.write(r['sha256']+'  '+str(f)+'\n')
write('provenance.csv','scan panel institution shelfmark yale_image_id local_file yale_original_url bytes width height sha256 local_birthtime retrieval version',sources)
print(PIL.__version__)
