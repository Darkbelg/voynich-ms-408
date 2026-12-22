from audit import *
import hashlib
data=rows('observations.tsv');prov=rows('provenance.csv')
local=[]
for i,(d,p) in enumerate(zip(data,prov),2):
    assert i==int(p['output_row'])
    p['spans_row']=''
    if p['scope']=='local window':
        local.append(d);p['spans_row']=len(local)+1
write('spans.tsv',local);write('provenance.csv',prov)
links=['# Offline guide','','Yale University Library, Beinecke MS 408. [File metadata and SHA-256](sources.csv). Full-resolution crops retain margins. All target and crop bounds are in [targets.csv](targets.csv).','','|Scan|Panel|Original|Yale|Close views|','|---|---|---|---|---|']
src=[]
for s in rows('../sources.csv'):
    n=s['order'];filename='../../../../'+s['file']
    assert Path(filename).is_file()
    crops=' '.join('['+t['target']+']('+t['path']+')' for t in rows('targets.csv') if t['scan']==n)
    links.append(f"|{n}|{s['yale_label']}|[TIFF]({filename})|[{s['image_id']}]({s['yale_original_url']})|{crops}|")
    src.append(dict(s,file=filename,institution='Yale University Library / Beinecke MS 408',local_access='2026-12-17',version='Yale image_id and hash, download date unknown'))
links+=['','## Separate readings','']
for r in rows('ledger.csv'):
    links.append('- '+r['reader']+' · '+' · '.join(f'[{Path(p).name}]({p})' for p in (r['raw']+' '+r['reports']).split()))
links+=['','## Lead inspections','','Context filenames give scan, x0, y0, x1, y1. Red corners in search sheets mark search rectangles. Labels are scan/rank, x0, y0 and number of selected pixels.','']
for p in sorted(Path('detail').glob('*.png'))+sorted(Path('search').glob('*.png')):
    links.append(f'- [{p}]({p})')
Path('links.md').write_text('\n'.join(links)+'\n')
write('sources.csv',src)
print(len(local),sum(bool(d['gap_px']) for d in local))
