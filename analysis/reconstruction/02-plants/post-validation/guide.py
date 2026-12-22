from prepare import *
blocks=['# Local evidence and original accounts','', 'Yale University Library, Beinecke MS 408. [Indexed metadata and SHA-256](sources.csv) · [Filtered geometry](panels.csv) · [Strip coordinates](strips.csv) · [Close view coordinates](regions.csv) · [Additional crops](extra.csv). All paths here start from the post-validation directory. The reduced face views give orientation only. Native strips are named scan-x0-y0-x1-y1. Scale dots in the separate axis views mark 100 px horizontally and 50 px vertically.','']
for s in read('sources.csv'):
 n=s['order']
 blocks.extend([f"## {n} · f{s['yale_label']}",'',f"[Local TIFF]({s['local']}) · [Yale {s['image_id']}]({s['yale_original_url']}) · [Context](views/{n}.jpg) · [Limits](limits.md#s{n})",''])
 for r in read('ledger.csv'):
  if n in [r['first'],r['second']]:
   paths=[p for p in (r['reports']+' '+r['files']).split() if not Path(p).stem.isdigit() or Path(p).stem==n]
   blocks.append('Reader '+r['reader']+' · '+' · '.join(f'[{Path(p).name}]({p})' for p in paths))
   blocks.append('')
 blocks.append('Native strips · '+' · '.join(f"[{r['y0']}–{r['y1']}]({r['file']})" for r in read('strips.csv') if r['scan']==n))
 blocks.append('')
 blocks.append('Close views · '+' · '.join(f"[{r['region']}]({r['file']})" for r in read('regions.csv') if r['scan']==n)+' · '+' · '.join(f"[{r['x0']},{r['y0']}]({r['file']})" for r in read('extra.csv') if r['scan']==n))
 blocks.append('')
 blocks.append('Scale · '+' · '.join(f"[{p.stem}]({p})" for p in sorted(Path('axis').glob(n+'-*.png'))))
 blocks.extend(['',f'[Peripheral search](search/{n}.png) · [Unboxed patches](checks/{n}.png) · [Patch locations](checks/{n}.csv)',''])
Path('guide.md').write_text('\n'.join(blocks))
