"""Generate offline links for the supplement only."""
from pathlib import Path
import csv
def rows(p):return list(csv.DictReader(open(p)))
ls=rows('ledger.csv')
cov=rows('coverage.csv')
with open('navigation.md','w') as f:
 print('''# Reading index

[Image sources](sources/links.md) · [Scan and panel counts](coverage.csv) · [Next windows](frontier.csv) · [Exact recorded limits](runs.csv)

Each panel map shows four-to-one reductions of the original. Orange indicates new windows of the odd-numbered reader, blue those of the even-numbered reader, green the intersection and purple earlier windows alone. At four-to-one reduction, thin edges and isolated points can disappear. Consult the saved spans for exact recorded positions. The earlier red underlines in the paired survey views mark only the lower edges of first-version boxes. The underlines were used for planning by the lead and were not given to readers.

|Scan|Panel map|Original|Planning view|Odd reader|Even reader|
|---|---|---|---|---|---|''',file=f)
 for j,r in enumerate(z for z in cov if z['panel']):
  n,p=r['scan'],r['panel']
  pair=[' '.join(f"[{a} {q['batch']}]({q['report']})" for q in ls if q['reader']==a) for a in (r['odd'],r['even'])]
  print(f"|{n}|[{p}](map/{n}-{p}.png)|[TIFF]({r['source']})|[survey](map/{j//2*2:02}.png)|{pair[0]}|{pair[1]}|",file=f)
 print('''
## Reading order

Use the panel order above, then the [A and B](routes.txt), [C and D](continuations.txt) and [E](ends.txt) instructions. Each line in those files gives the scan and panel followed by successive search windows and the visual route. The two readers in a pair have opposite panel orders within each pass. The run numbers are local. A single arc can be split by one reader and continuous for the other. The [ledger](ledger.csv) points to both raw tables and the instructions actually delivered.

For a partly read horizontal field, start with the row guides in section order, check each location against the panel map and original, then trace from the recorded endpoint of any intersecting run. On rings follow the actual arc in the linked crops. For the six middle-tier edges of 158 use the [seam table](seams.csv). The next windows prioritize unfinished ink. They do not designate all other writing as finished.''',file=f)
