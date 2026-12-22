"""Image-only navigation sheets. Original pixel coordinates are in the two input tables."""
import csv
from pathlib import Path
base=Path(__file__).resolve().parent
for typ in ('herbal','fragment'):
 rows=list(csv.DictReader((base/(typ+'.csv')).open()))
 for g in range(1,8):
  sel=[r for r in rows if (int(r['id'].lstrip('H'))-1)//(25 if typ=='herbal' else 40)==g-1]
  if not sel:continue
  out='<!doctype html><style>body{display:grid;grid-template-columns:repeat('+('5' if typ=='herbal' else '8')+',1fr);margin:0;gap:3px}section{min-width:0;text-align:center;font:14px sans-serif}svg{width:100%;height:'+('310' if typ=='herbal' else '242')+'px;display:block}</style>'
  for r in sel:
   l,t,x,y=[int(r[k]) for k in ('left','top','right','bottom')]
   f=base.parent.parent/'inventory/views'/('%03d.jpg'%int(r['scan']))
   out+=f"""<section><svg viewBox="{l} {t} {x-l} {y-t}"><image width="{r['width']}" height="{r['height']}" href="{f}" preserveAspectRatio="none"/></svg>{r['id']} • {r['folio']}</section>"""
  (base/'guides'/f'{typ}{g}.html').write_text(out)
