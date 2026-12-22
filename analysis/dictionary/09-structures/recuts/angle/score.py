from pathlib import Path
import csv,re,json
from collections import Counter,defaultdict
H=Path(__file__).parent.resolve()
def votes(side,reader):
 codes={}
 for part in ('1','2'):
  for line in (H/side/(reader+part+'.txt')).read_text().splitlines():
   j,*vs=line.split();j=int(j)
   assert len(vs)==20 and all(re.fullmatch('[YN?][LFO?]' if side=='left' else '[TXON?]',v)for v in vs),line
   for i,v in enumerate(vs,1):
    k=(j-1)*20+i
    assert k not in codes
    codes[k]=v
 assert set(codes)==set(range(1,481))
 return codes
raw={(s,r):votes(s,r) for s in ('left','right')for r in 'ab'}
def shared(a,b):return a if a==b else '-'
def records():
 for i,r in enumerate(csv.DictReader(open(H/'key.csv')),1):
  a,b,c,d=[v[int(r[s])]for (s,_),v in raw.items()]
  left=shared(a[0],b[0]);form=shared(a[1],b[1]);right=shared(c,d)
  valid=left in 'YN' and right in 'TXO'
  y=right=='T'
  ok=(left=='Y')==y
  yield dict(id=i,**r,la=a,lb=b,ra=c,rb=d,pair=left,ending=form,next=right,copy=int(ok)if valid else '',alternate=int(not ok)if valid else '',always=int(y)if valid else '',never=int(not y)if valid else '',link=f'../../index.html#shafts/{i}')
def write(name,items):
 with open(H/(name+'.csv'),'w')as f:
  w=csv.DictWriter(f,list(items[0]));w.writeheader();w.writerows(items)
def analyse(n,rows):
 good=[r for r in rows if r['copy']!='']
 yes=[r for r in good if r['pair']=='Y'];no=[r for r in good if r['pair']=='N']
 a,b=[sum(r['always']for r in t)for t in (yes,no)]
 fav=a*(len(no)-b);anti=(len(yes)-a)*b
 return dict(scan=n,all=len(rows),used=len(good),omit=len(rows)-len(good),**{t:sum(r[t]for r in good)for t in ('copy','alternate','always','never')},both=a,only_left=len(yes)-a,only_right=b,neither=len(no)-b,favour=fav,against=anti,tie=len(yes)*len(no)-fav-anti)
rows=list(records());write('scores',rows)
stats=[analyse(n,[r for r in rows if int(r['scan'])==n])for n in sorted(set(int(r['scan'])for r in rows))]
write('scans',stats)
print(analyse('all',rows))
print('pairwise',sum((Counter({k:r[k]for k in ('favour','against','tie')})for r in stats),Counter()),Counter((r['favour']>r['against'])-(r['favour']<r['against']) for r in stats if r['favour']+r['against']+r['tie']))
print('pair',Counter(r['pair']for r in rows),'right',Counter(r['next']for r in rows))
print('end',Counter((r['ending'],r['next'])for r in rows if r['next']in 'TXO'))
print('L',[(r['id'],r['scan'],r['pair'],r['next'])for r in rows if r['ending']=='L'][:20])
(H/'data.js').write_text('const shaftCases='+json.dumps(rows,separators=(',',':'))+';\n')
