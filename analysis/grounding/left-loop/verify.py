"""Cross-check the report from the two raw readings, independent counts and source files."""
from prepare import *
from merge import load
from fractions import Fraction
import re,json
from urllib.parse import unquote
def check(folder,ref):
 if ref.startswith(('http://','https://','#')):return
 file=folder/unquote(ref.split('#')[0])
 assert file.exists() and file.stat().st_size>0,str(file)
for path in here.rglob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',path.read_text()):check(path.parent,loc)
for loc in re.findall(r'(?:href|src)="([^"]+)"',(here/'index.html').read_text()):check(here,loc)
print('PASS  Local links and reader notes')
a=load();s=read('sites.tsv');indexed=read(src)
assert len(a)==len(s)==1708==len(set(r['ink'] for r in a))
for r,q in zip(a,s):assert all(str(val)==q[k] for k,val in r.items())
assert {r['scan'] for r in s if r['sample']!='supplement'}==set(map(str,first+second))
want={(r['run'],str(j)) for r in indexed if r['use']=='1' and (int(r['scan']) in first+second or r['section']!='zodiac' and r['signs'] in (A,B,'◇'+A,'◇'+B)) for j,g in enumerate(r['signs']) if g=='■'}
assert want=={(r['run'],r['at']) for r in s}
assert Counter(r['exact'] for r in s)=={'':983,'A':326,'DA':339,'B':34,'DB':26}
assert Counter(r['left'] for r in s)=={'N':1064,'R':550,'P':20,'?':37,'-':37}
assert sum({r['a'][0],r['b'][0]}==set('RN') for r in s)==1
for batch in range(1,10):
 for plate in range(1,11 if batch<=7 else 10):
  check(here,f'plates/{batch}-{plate:02}.png')
def key(r):return r['a']=='RR' and r['b']=='RR'
def good(r):return r['a']==r['b'] and r['a'] in ('RR','NR')
def count(g,attr='prefix',opts=('▲','◇▲')):
 return [(sum(key(r) for r in g if r[attr]==x),sum(good(r) for r in g if r[attr]==x)) for x in opts]
main=[r for r in s if r['sample']!='supplement']
extra=[r for r in s if r['sample']=='supplement']
assert len(main)==1034 and len(extra)==674
assert sum(good(r) for r in s)==1379 and sum(key(r) for r in s)==461
assert count(main)==[(115,277),(57,224)]
assert count([r for r in main if r['firm']=='1'])==[(49,113),(23,96)]
assert count(main,'continuous')==[(127,326),(59,226)]
assert count(main,'last',('□','▲'))==[(3,55),(189,546)]
assert count(main,'next',('◆','●'))==[(58,108),(62,278)]
assert count(main,'first_on_line',('1','0'))==[(61,120),(227,740)]
assert count(main,'interference',('1','0'))==[(116,374),(76,186)]
assert count(extra,'exact',('A','DA','B','DB'))==[(96,235),(52,234),(14,27),(11,23)]
assert count([r for r in extra if r['firm']=='1'],'exact',('A','DA'))==[(38,85),(11,89)]
print('PASS  3,416 independent site ratings, 1,708 positions, all four groups and reported counts')
def contrast(fields,expected):
 d=defaultdict(list)
 for r in main:d[tuple(r[f] for f in fields)].append(r)
 diff=[]
 for g in d.values():
  (u,n),(v,m)=count(g)
  if n and m:diff.append((Fraction(u,n)-Fraction(v,m),Fraction(n*m,n+m),n+m))
 ch=(sum(x>0 for x,w,k in diff),sum(x<0 for x,w,k in diff),sum(x==0 for x,w,k in diff),sum(k for x,w,k in diff))
 assert ch==expected
 delta=sum(x*w for x,w,k in diff)/sum(w for x,w,k in diff)
 report=next(r for r in read('comparisons.tsv') if r['study'] in ('sample','checks') and r['match']==' '.join(fields) and r['rule']=='right')
 assert abs(float(delta)*100-float(report['adjusted_points']))<.00051
contrast(['scan'],(9,5,0,497))
contrast(['scan','suffix'],(27,7,17,252))
contrast(['scan','segment'],(32,12,45,275))
contrast(['scan','segment','suffix'],(5,2,8,32))
aa=read('pairs.tsv')[:15]
assert all(t['groups']=='A A' for t in aa)
assert Counter(t['left'] for t in aa)=={'NN':6,'NR':5,'RN':1,'RR':3}
assert [t['id'] for t in aa if t['firm']=='11' and len(set(t['left']))>1]==['9','10']
assert [(r['one'],r['two']) for r in aa]==[(x['ink'].split()[1],y['ink'].split()[1]) for x,y in zip(indexed,indexed[1:]) if x['scan']==y['scan'] and x['segment']==y['segment'] and x['signs']==y['signs']==A and x['use']==y['use']=='1']
for sub,n in [('contexts',14),('pairs',33)]:
 for j in range(1,n+1):check(here,f'{sub}/{j:02}.png')
print('PASS  Matched contrasts, adjacent repeats and comparison passages')
app=(here/'gallery.js').read_text().splitlines()
cards,pairs=[json.loads(line.split('=',1)[1][:-1]) for line in app]
assert len(cards)==len(s) and pairs==read('pairs.tsv')
photos=read('gallery.tsv')
assert len(photos)==len(s)
for q,card,p in zip(s,cards,photos):
 assert all(card[k]==q[k] for k in card.keys() & q.keys())
 assert q['ink']==p['ink'] and card['photo']==p['photo'] and digest(here/p['photo'])==p['checksum']
 assert card['yale']==sources[q['scan']]['yale_original_url']
 for k in ['file','photo','platefile']:check(here,card[k])
register=read('register.tsv')
assert len(register)==138 and {r['order'] for r in register}=={r['scan'] for r in s}
for r in register:
 assert digest(here/r['file'])==r['sha256']
print('PASS  All 1,708 gallery details, 138 source checksums and Yale links')
