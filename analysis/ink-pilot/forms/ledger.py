"""Lead field records. Input x,y refer to 1:1 views including 60px margins. Export TIFF locations."""
import csv,collections
rows={r['id']:r for r in csv.DictReader(open('../pilot.csv'))}
# region, row from top, anchors in row. Last field is a note if needed.
records=[]
def put(i,row,s):
 r=rows[i]
 for a in s.split():
  key,X,Y,*detail=a.split(',')
  x=int(X)+int(r['x0'])-60
  y=int(Y)+int(r['y0'])-60
  records.append([i,r['folio_or_panel'],row,x,y,x-45,y-78,x+106,y+65,key[0],key[1],*[' '.join(detail)],'lead'])
put('A2',1,'P-,155,198,open-foot S?,332,188,broken-arc B-,469,182,extra-scoop U+,693,179,one S+,1014,168')
put('A2',2,'S+,206,278 P-,344,265,cup T+,555,265,short-or-broken-bar')
put('A2',3,'B-,199,355,scoop S+,835,327 P-,1013,317,cup')
put('A2',4,'B-,172,445,scoop S?,340,428,faint-arc P-,544,406,cup U+,899,402,one')
put('B4',1,'B-,148,94,cup T+,504,101 P-,566,96,angular S+,619,99 T+,720,96')
put('B4',2,'B-,143,186,cup T+,319,187 P-,584,189,angular S+,646,190,second-dotlike T+,776,192 T+,1050,197')
put('B4',3,'P-,181,244,angular S?,243,248,joined-first-broken-arc B-,356,254,cup S+,544,251 T+,663,250 T+,915,251 T+,1359,252,result-in-context')
put('B4',4,'S+,253,315 P-,395,313,bridge B-,423,316,cup S+,675,315 U+,899,316,one-or-fused')
put('B4',5,'B-,141,407,cup T+,644,406 P+,707,406,small-ring S?,930,409,broken-arc T+,1054,407,small-light-centre')
put('C3',1,'P-,283,88,cup B-,445,87,cup T+,774,84')
put('C3',2,'B-,68,182,ring T+,526,179 P-,582,174,cup T+,964,175')
put('C3',3,'P-,114,231,cup B+,293,242,high-angular-return S+,748,239 U?,1107,246,tip-merges-with-next-row')
put('C3',4,'B-,158,292,cup T+,342,292 P-,408,297,angular S+,468,301 U+,705,302,one T+,1060,302')
put('C3',5,'B-,288,354,cup P-,552,357,angular T?,679,359,solid-dark')
put('C3',6,'B-,151,420,cup P-,321,427,angular U+,938,435,one T+,1035,443 T-,1234,441,bar-through-stepped-post-no-small-ring-context')
with open('ledger.csv','w') as f:
 w=csv.writer(f)
 w.writerow('id folio row approx_x approx_y x0 y0 x1 y1 anchor result note reader'.split())
 w.writerows(records)
for key in 'TPSBU':
 print(key,collections.Counter(r[10] for r in records if r[9]==key))
