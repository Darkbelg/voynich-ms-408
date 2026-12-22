from pathlib import Path
import csv
rows=[l.strip().split('|') for l in open('routes.txt') if l.strip()]
panels=list(csv.DictReader(open('sources/panels.csv')))
for j,(key,*targets) in enumerate(rows):
 assert key==panels[j]['scan']+' '+panels[j]['panel']
for i in range(1,11):
 d=Path('readers')/f'{i:02}';d.mkdir(exist_ok=True)
 scans=[r['scan'] for r in csv.DictReader(open('../assignment.csv')) if r['reader']==d.name]
 sub=[r for r in rows if r[0].split()[0] in scans]
 if not sub or (d/'task.md').exists():continue
 if i%2==0:sub.reverse()
 with open(d/'task.md','w') as f:
  print(f'''Continue alone as reader {i:02} with your earlier restrictions. No agents, network, other notes or studies, test or other scans. Preserve all earlier files and others' work. Only write under analysis/reconstruction/04-foldouts/supplement-01/{d}. From project root use python3 analysis/reconstruction/04-foldouts/supplement-01/view.py {i:02} SCAN PANEL [x0 y0 x1 y1]. Save whole contexts and new original crops. Inspect actual size with neighbouring rows. Use these instructions only and the designated original scans. These are navigation targets, not boundaries. Expand to natural row ends, staying on the designated surface and away from exposed backing.
Do both A and B in separate passes in the order below. Use {'increasing x, down verticals, clockwise on curves' if i%2 else 'decreasing x, up verticals, counterclockwise on curves'} within rows, reversing endpoints as necessary to cover the same requested stretch. No assumed script, order, divisions or meaning. Describe ALL intervening ink in successive short spans (~60–130px each, adjust to ink), include small slants, gaps, uncertain divisions, crossings and neighbouring ink. No mechanical segmentation. Record faint, obscured or unresolved parts as such. Record gap_px BEFORE current span along traversal within the same line only if measured, otherwise blank. Explain method and direction changes.
Save spans-A.tsv report-A.md and spans-B.tsv report-B.md progressively with header
scan\tpanel\treader\tline\torder\tx0\ty0\tx1\ty1\tobserved\talternatives\tgap_px\tstatus
IDs A1,A2 etc or B1,B2 etc unique within panel per run. Integer original TIFF pixels upper-left zero exclusive ends. Summarize each run with exact extent and end/continuation locations, remaining row or sector immediately adjacent with coordinates, and local links to crops in reports. Do both batches on every panel and return. If near context limit save current work and state resume point.''',file=f)
  for b,k in enumerate(['A','B'],1):
   print('\n##',k,file=f)
   for r in sub:print(r[0],r[b],file=f)
