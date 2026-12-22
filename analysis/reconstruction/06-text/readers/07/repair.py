import csv,itertools
for d in 'bc':
 rows=list(csv.reader(open(d+'/spans.tsv'),delimiter='\t'))
 out=[rows[0]]
 with open(d+'/corrections.md','w') as notes:
  print('Raw records retained. Restored explicit x starts and ends when the latter leaked into prose. Recomputed recorded left gaps from restored bounds, suppressing estimates below 6px. Envelopes here supersede raw notes. Order scan line left top right bottom. Overlapping tips do not establish contact.',file=notes)
  print('198 C4 gap 99 by grid, C6 ends before C7, D restored successive bends and corrected slope and missing paired strokes near x2000. 199 D right end extended down.' if d=='b' else '197 row 5 shared uncertain edge near 468. 200 short third row likely ends by x1508, no double count of right continuations. Row 4 takes higher stems at x1662 and row 5 lower stems. Assignment tentative.',file=notes)
  for (n,k),g in itertools.groupby(rows[1:],lambda r:(r[0],r[3])):
   a=list(g)
   for r in a:
    first,_,rest=r[9].partition(' ')
    if first.isdigit():r[5],r[7],r[9]=r[7],first,rest
   if d=='b' and n=='198':
    if k=='C':
     a[5][7]='1750';a[3][11]='99'
    if k=='D':
     a[4][7]='1435';a[5][5:8]=['1462','1535','1517']
     t=a[8].copy();t[5:8]=['2005','1535','2212'];t[9]='triangular bar oval tall pair two cups loop hook';a.insert(8,t)
     for r in a[4:]:r[8]='1724'
   if d=='b' and n=='199' and k=='D':
    for r in a[6:]:r[8]='1710'
   if d=='c' and n=='197' and k=='5':a[0][7]='468'
   if d=='c' and n=='200':
    if k=='3':a=a[:9]
    if k=='4':
     a=a[:12]+a[13:]
     a[12][5]='1950';a[12][9]='ring high pair cup double bend arch high bend arch raised curl';a[12][11]=''
    if k=='5':
     a=a[:10]
     a[-1][5:8]=['2027','430','2151'];a[-1][9]='ring tall pair arch raised bend';a[-1][11]=''
     for x,z,o in [(2153,2278,'arch raised bend arch crossed eye'),(2296,2430,'oval pair cup arch crossed eye')]:
      t=a[-1].copy();t[5],t[7],t[9]=str(x),str(z),o;a.append(t)
    if k=='6':
     a=a[:10]
     for x,z,o in [(2012,2124,'oval tall pair oval raised bend'),(2146,2274,'oval dark pair arch high return'),(2282,2422,'two tall pairs separated by arch and hook')]:
      t=a[-1].copy();t[5],t[7],t[9]=str(x),str(z),o;t[11]='';a.append(t)
     for r in a[10:]:r[8]='621'
   for j,r in enumerate(a):
    r[4]=str(j+1)
    if r[11]:
     gap=int(r[5])-int(a[j-1][7]);r[11]=str(gap) if gap>=6 else ''
    assert int(r[5])<int(r[7]) and (not j or int(a[j-1][7])<=int(r[5])),r
   print(n,k,a[0][5],min(int(r[6]) for r in a),a[-1][7],max(int(r[8]) for r in a),file=notes)
   out.extend(a)
 with open(d+'/corrected.tsv','w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(out)
 print(d,len(out)-1)
