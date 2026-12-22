from pathlib import Path
import csv
regions={135:'850 560 1190 1060',136:'560 1240 1240 1570',137:'195 240 665 1370',138:'2070 140 2700 660',
141:'1640 180 2340 2070',142:'900 280 1650 580',143:'310 220 1070 530',144:'1050 2800 2430 3230',145:'140 75 2250 535',146:'850 80 2390 480',
149:'260 2480 2100 3570',150:'800 2550 2220 3200',151:'200 1770 1130 2810',152:'410 640 2640 1370',153:'270 170 2430 870',154:'2290 1620 2740 2770',
'85r1':'270 2180 1150 2610','85r2':'730 1090 1200 2500','86v4':'3110 2690 3920 3070','86v6':'5530 2130 6650 2490','86v5':'430 1850 1360 2220','86v3':'4250 950 4700 2600',
'85v2':'770 1140 1110 1880','86r4':'3250 2830 3530 3600','86r6':'7190 420 7760 975','85v1':'840 5870 1510 6830','86r3':'3250 3600 3530 4320','86r5':'6450 6230 7440 7020'}
for d in sorted(Path('readers').glob('[0-9][0-9]')):
 i=int(d.name)
 with open(d/'batch3.md','w') as f:
  print('''Follow the same safeguards and order as before, working alone, no other files or agents. Save report3.md, spans3.tsv with C-prefixed line IDs and new original crops. Keep previous files. Use the same gap convention (preceding in inspection order) and explicitly document exceptions and measurement. Each panel below has a target rectangle in original TIFF pixels. Inspect the WHOLE rectangle at readable scale with adjoining context. Prioritize short isolated rows and lines among drawing, near margins and along paths. Record as many of these as possible, in small successive spans with divisions, crossings and uncertainty. Where continuous writing dominates instead, do the first two consecutive rows through the full target width (or height if rotated). On a curve follow the arc through the box. If an assigned piece is already covered exactly, record the next adjacent stretch beyond it and explain. State what remains per rectangle. No new interpretations requested. Finish this batch and return.''',file=f)
  for line in (d/'batch2.md').read_text().splitlines()[1:]:
   n,p,*_=line.split()
   print(n,p,regions.get(int(n),regions.get(p)),file=f)
