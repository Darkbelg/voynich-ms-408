from pathlib import Path
for d in sorted(Path('readers').glob('??')):
 order=[r.split()[:2] for r in (d/'task.md').read_text().split('## A\n')[1].split('## B')[0].strip().splitlines()]
 routes={tuple(l.split('|')[0].split()):l.strip().split('|')[1:] for l in open('continuations.txt')}
 with open(d/'next.md','w') as f:
  print('''Two additional passes, C then D. Same surfaces, ownership, restrictions, context, orientation, TSV, links, notes and gap rules as task.md. Preserve previous work unchanged. Save separate spans-C.tsv, report-C.md, spans-D.tsv, report-D.md. IDs C1 etc then D1 etc within each panel. Reuse your own context images. These are navigation locations only. Expand crop as needed. Finish actual courses with successive short detailed spans. Mark unresolved pieces and exact next endpoints. Document any necessary departures, particularly if a locator differs from actual ink. If a target is already fully recorded in your own A or B, take the contiguous unrecorded continuation and state which. If context becomes short, save completed work and give resume point. No other readers' work or earlier studies.''',file=f)
  for j,key in enumerate('CD'):
   print('\n##',key,file=f)
   for a in order: print(*a,routes[tuple(a)][j],file=f)
for d in sorted(Path('readers').glob('??')):
 order=[r.split()[:2] for r in (d/'task.md').read_text().split('## A\n')[1].split('## B')[0].strip().splitlines()]
 routes={tuple(l.split('|')[0].split()):l.strip().split('|')[1] for l in open('ends.txt')}
 with open(d/'last.md','w') as f:
  print('''Final pass E. Same working rules, order, independence and constraints as your task.md. Preserve earlier records. Save spans-E.tsv and report-E.md with E1 etc per panel, short successive detailed spans, estimated edges, measured gap before if known, exact endpoints, next untraced coordinates and relative context links. Use the actual ink around these positions, complete the requested stretches, note any discrepancy with locator, save incrementally. No other readers or studies. Return on finishing E.\n\n## E''',file=f)
  for a in order:print(*a,routes[tuple(a)],file=f)
