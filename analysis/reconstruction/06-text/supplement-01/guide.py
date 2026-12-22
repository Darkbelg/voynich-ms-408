from assemble import *
def write():
 with open('local.md','w') as f:
  def note(*a):print(*a,file=f)
  note('# Local guide\n')
  note('See the [source records](sources-offline.csv), [navigation inputs](sources.csv), [row register](row-register.csv) and [exception windows](pending.csv). Each plate link gives its starting y in original TIFF pixels. The white frame occupies 50 pixels at left and 24 at top. The final plate ends at y3400. Half-scale context images have no frame.\n')
  note('Scan and original | Source | Context | Native plates | Independent notes')
  note('---|---|---|---|---')
  for s,r in sources.items():
   links=' '.join(f'[{i}](plates/{s}-{i}.png)' for i in range(100,3000,400))
   ns=' '.join(f'[{a}](readers/{a}/notes.md)' for a in pairs[s])
   note(f"[{s} · {r['panel']}]({r['local']}) | [Yale {r['version']}]({r['yale']}) | [Overview](plates/{s}-overview.jpg) | {links} | {ns}")
  note('\n## Prior coverage only\n')
  note('The following files are linked for the earlier coverage limits. No new sparse or binding scan was opened. See [version 1 metadata and checksums](../sources.csv).\n')
  for r in read('../sources.csv'):
   s=int(r['scan'])
   if 206<=s<=213:note(f"- [{s} · {r['label']}](../{r['local_from_06']}) · [Yale {r['image_id']}]({r['original_url']})")
  note('\n## Reading files\n')
  for a in sorted(set(t['reader'] for t in read('assignment.csv'))):
   note(f'- Reader {a} · [notes and key](readers/{a}/notes.md) · [submitted spans](readers/{a}/spans.tsv) · [working files](readers/{a}/)')
 with open('outside.csv','w') as f:
  w=csv.writer(f);w.writerow('scan x0 y0 x1 y1 reason'.split())
  for s,(x,X) in safe.items():
   W,H=int(cov[s]['width']),int(cov[s]['height'])
   for a,b,c,d,why in [(0,0,W,100,'above context'),(0,100,x,3400,'left guard'),(X,100,W,3400,'right guard'),(0,3400,W,H,'below context')]:w.writerow([s,a,b,c,d,why])
   if s==202:w.writerow([s,430,1880,495,2500,'masked'])
 with open('inputs.csv','w') as f:
  w=csv.writer(f);w.writerow(['local','sha256','role'])
  for path,role in [('../../../../index.csv','Yale index'),('../../10-checks/split.csv','partition'),('../frozen.sha256','accepted V1'),('../coverage.csv','previous sampling'),('../assignment.csv','reader order'),('../sources.csv','source metadata'),('../lines.csv','earlier envelopes only'),('../lead/queue.csv','navigation suggestions only')]:
   w.writerow([path,hashlib.sha256(Path(path).read_bytes()).hexdigest(),role])
if __name__=='__main__':write()
