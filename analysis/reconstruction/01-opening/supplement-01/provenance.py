from make import *
import datetime
sources=[]
with open('sources.md','w') as f:
 print('# Original sources and assigned views\n\nYale University Library, Beinecke MS 408. Local originals verified 2026-12-17. [Metadata and hashes](provenance.csv) from [the Yale index](../../../../index.csv) and [panel navigation](../../../../inventory/panels.csv). Original download dates and upstream revisions are not recorded. No new retrieval.\n\nScan | Panel | Local | Yale | Assigned native crops\n---|---|---|---|---',file=f)
 for s in sorted(dev):
  r=index[s];p=root/r['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
  assert p.stat().st_size==int(r['bytes'])
  with Image.open(p) as im:assert im.size==(int(r['width']),int(r['height']))
  sources.append([s,panel[s],r['image_id'],'Yale University Library',p,r['yale_original_url'],'unknown','2026-12-17',r['width'],r['height'],r['bytes'],r['sha256']])
  names=sorted({a['id'] for q in Path('.').glob('r??/?.csv') for a in read(q) if int(a['scan'])==s})
  print(f"{s:03} | {panel[s].strip('[]')} | [TIFF]({p}) | [{r['image_id']}]({r['yale_original_url']}) | "+' '.join(f'[{i}](views/{i}.png)' for i in names),file=f)
write('provenance.csv','scan panel image_id institution local original retrieval_date verified width height bytes sha256',sources)
