import csv
from collections import Counter
rows=list(csv.DictReader(open('forms.tsv'),delimiter='\t'))
# Peak shaft centre, centre of next outline, projected clearance, after native-scale check.
shaft=[
(1258,1295,'thread'),(1334,1356,'thread'),(1543,1570,'thread'),(1892,1919,'thread'),
(939,969,'thread'),(1314,1343,'thread'),(1282,1311,'uncertain'),(1499,1527,'thread'),(1844,1870,'thread'),
(1847,1870,'uncertain'),
(489,520,'thread'),(705,730,'thread'),(634,652,'thread'),(807,833,'thread'),(960,988,'thread'),
(278,300,'thread'),(753,784,'thread'),(1009,1041,'thread'),
(1253,1288,'thread'),(938,975,'thread'),(1420,1446,'thread')]
# First comparable pair in each row with a definite shaft. Foot, following centre, visible clearance and call.
control={'11':(1026,1064,'gap ~18','N'),'21':(953,979,'gap ~6','Y'),'22':(999,1019,'thread','N'),
'23':(1351,1379,'gap ~7','N'),'41':(1006,1029,'gap ~5','N'),'42':(684,701,'thread','N'),
'43':(0,0,'foot at edge','-'),'82':(1157,1180,'gap ~3','Y'),'83':(1016,1044,'gap ~5','Y')}
out=[]
seen=set()
assert len(shaft)==sum(r["type"]=="T" for r in rows)
for r,(x,j,c) in zip([r for r in rows if r['type']=='T'],shaft):
 k=r['row']
 a='edge' if k=='24' or x==1009 else 'yes'
 b=r['outcome'] if a=='yes' else '-'
 pair=['-']*5
 if k not in seen and a=='yes':
  foot,next_x,gap,z=control[k]
  p=next((s['box'] for s in rows if s['type']=='P' and s['row']==k),'-')
  pair=[p,foot,next_x,gap,z]
  seen.add(k)
 h=int(r['h'])
 assert j-x<=2.5*h
 out.append([k,h,r['box'],x,j,c,a,b,*pair])
with open('joins.tsv','w') as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('row h box shaft next contact eligible ring control_box foot control_next control_contact control_ring'.split())
 w.writerows(out)
for i in '12345678':
 a=[r for r in out if r[0][0]==i]
 print(i,Counter(r[7] for r in a),Counter((r[7],r[-1]) for r in a if r[-1]!='-'))
