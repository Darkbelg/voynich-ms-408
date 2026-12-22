from pathlib import Path
import csv
# Original x,y anchors, navigation only
anchors={
135:((740,1630),(1200,2860)),136:((1350,2110),(820,3090)),137:((1410,1590),(1390,2750)),138:((1710,1700),(1620,2920)),
141:((975,1740),(930,2820)),142:((1510,1350),(1670,2740)),143:((1490,1720),(1460,2820)),144:((1590,1660),(1780,2890)),145:((1120,1570),(1120,2850)),146:((1650,1710),(1670,2850)),
149:((1300,1740),(1450,2430)),150:((1560,1660),(1620,2510)),151:((1400,1530),(1660,2870)),152:((1710,1760),(1450,2770)),153:((1400,1430),(1810,2910)),154:((1300,1640),(1230,2750)),
'85r1':((1340,1590),(1300,2550)),'85r2':((2520,1720),(1810,2610)),'86v4':((5190,1760),(4130,2970)),'86v6':((6450,1680),(6490,2810)),'86v5':((1290,1670),(1260,2620)),'86v3':((3440,1500),(3500,3320)),
'85v2':((1920,2250),(1850,2860)),'86r4':((3490,1970),(4290,2620)),'86r6':((6150,2660),(6540,2920)),'85v1':((1860,4920),(1980,6470)),'86r3':((4210,5100),(4300,6660)),'86r5':((6580,5160),(6610,6600))}
panels=list(csv.DictReader(open('sources/panels.csv')))
for d in sorted(Path('readers').glob('[0-9][0-9]')):
 i=int(d.name)
 scans={a['scan'] for a in csv.DictReader(open('assignment.csv')) if a['reader']==d.name}
 sub=[r for r in panels if r['scan'] in scans]
 if not i%2:sub.reverse()
 with open(d/'batch2.md','w') as f:
  print('''Work alone on your original assigned material only. No launches, previous studies, or other readers. Preserve batch 1 files unchanged. Save separate spans2.tsv and report2.md under your directory with the original schema, unique line IDs prefixed B, gap before in local inspection order (blank when unmeasured, specify how measured and direction). Reuse your own contexts, save new original crops. Record precise line boxes plus links and specifics on remaining regions. Work in the panel order below. In each panel locate the closest sustained row, curve or separate writing to each (x,y) in order. Follow at least 600 px per anchor or the entire shorter inscription, in successive small detailed spans. For short ones include adjacent short rows. Include faint/crossing ink and possibilities of different divisions. Use original traversal instruction, explicitly state deviations. Stay inside the assigned surfaces, omit exposed page edges. Estimates must be marked. Save incrementally, finish all panels for this batch and return.''',file=f)
  for r in sub:
   n,p=int(r['scan']),r['panel'];a=anchors.get(n,anchors.get(p))
   print(n,p,*(a if i%2 else a[::-1]),file=f)
