from prepare import *
from collections import Counter,defaultdict
import numpy as np
pairs=read('pairs.csv');sources=read('sources.csv');regions=read('regions.csv')
by_scan={r['order']:r for r in sources}
def bounds(d):return tuple(int(d[k]) for k in ('x0','y0','x1','y1'))
def classify(r):
 n=r['scan'];x,y,X,Y=bounds(r)
 if r['line'].startswith(('margin','outer','spot','dot')):return 'peripheral'
 if (n in ('69','87') and X<=140) or (n=='88' and x>=2700):return 'edge'
 if n=='88' and y>=3200:return 'under sheet'
 if n=='69' and 330<y<1250 and x<1800 and X>400:return 'upper'
 if n=='69' and y>=2000 and y<2800 and X>400:return 'lower'
 if n=='70' and x>=750 and X<2100 and y<2350:return 'main'
 if n=='79' and 700<=y<1550 and X>230:return 'left' if x<1020 else 'right'
 if n=='80' and 330<=y<1820 and X>430:return 'right' if x>=1950 else 'left'
 if n=='87' and x<1840 and 280<y<1020:return 'upper'
 if n=='87' and x<1950 and 1550<y<2140:return 'lower'
 if n=='88' and y<1410 and x>=780 and r['line'].rstrip('LR').isdigit():return 'main'
 return 'peripheral'
def records(r):
 path=Path('readers')/r
 for f in sorted(path.glob('*.tsv')):
  for i,d in enumerate(read(f),2):
   assert list(d)==('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()) and None not in d.values(),(f,i,d)
   n=d['scan'];s=by_scan[n];x,y,X,Y=bounds(d)
   assert 0<=x<X<=int(s['width']) and 0<=y<Y<=int(s['height']) and d['panel']==s['yale_label'] and d['reader']==r,(f,i,d)
   held=''
   if n=='69' and r=='03' and f.name=='69.tsv' and X<=110:held='earlier edge grouping'
   elif n=='88' and d['line'] in ['base','E'] and y>=3200:held='under sheet'
   elif (n,r,d['line'],d['order'])==('88','08','8','8'):held='drawn head'
   elif X-x>500:held='wide window'
   yield d,dict(source=str(f),row=i,scan=n,reader=r,area=classify(d),held=held)
def mask(rows,shape):
 a=np.zeros(shape,bool)
 for r in rows:
  x,y,X,Y=bounds(r);a[y:Y,x:X]=True
 return a
def holes(mask,n):
 active={};out=[]
 for y,row in enumerate(mask):
  current={}
  for x,X in np.flatnonzero(np.diff(np.r_[False,row,False])).reshape(-1,2):
   if (x,X) in active:rec=active[x,X];rec['y1']=y+1
   else:rec=dict(scan=n,x0=x,y0=y,x1=X,y1=y+1);out.append(rec)
   current[x,X]=rec
  active=current
 return out
def context(r):
 n=r['scan'];x,y,X,Y=bounds(r)
 return ' '.join(t['file'] for t in read('strips.csv') if t['scan']==n and int(t['core_y0'])<Y and int(t['core_y1'])>y)
def collect():
 raw=[];prov=[];spans=[];ledger=[];assigned=[];lines=defaultdict(list);gaps=[];keys=set()
 for pair in pairs:
  r=pair['reader'];path=Path('readers')/r;reports=sorted(path.glob('*.md'))
  assert (path/'report.md').exists()
  seen=Counter()
  for d,t in records(r):
   raw.append(d);n=d['scan'];seen[n]+=1
   k=(r,n,d['line'],d['order']);assert k not in keys,k;keys.add(k)
   if not t['held']:
    if k==('05','79','2','2'):
     assert d['gap_px']=='34'
     d=dict(d,gap_px='48',status='reader correction / see 05 report')
    spans.append(d);lines[k[:3]].append(d)
    if d['gap_px']:gaps.append(d)
   prov.append(dict(**t,raw_row=len(raw)+1,spans_row='' if t['held'] else len(spans)+1,context=context(d)))
  assert set(seen)=={pair['first'],pair['second']}
  ledger.append(dict(**pair,role='resumed original reader',agent='r'+r,effort='low',state='filed',raw_rows=sum(seen.values()),reports=' '.join(map(str,reports)),files=' '.join(map(str,sorted(path.glob('*.tsv')))),gap='following increasing x'))
  for i,n in enumerate([pair['first'],pair['second']],1):assigned.append(dict(reader=r,scan=n,position=i))
 write('ledger.csv',ledger);write('assignment.csv',assigned)
 write('raw.tsv',raw);write('spans.tsv',spans);write('provenance.csv',prov)
 envelopes=[]
 for (r,n,line),rows in lines.items():
  x,y,X,Y=zip(*(bounds(d) for d in rows))
  envelopes.append(dict(scan=n,reader=r,line=line,x0=min(x),y0=min(y),x1=max(X),y1=max(Y),windows=len(rows),context=context(dict(scan=n,x0=min(x),y0=min(y),x1=max(X),y1=max(Y)))))
 write('lines.tsv',envelopes)
 coverage=[];uncovered=[];outside=[];singles=[]
 for n,s in by_scan.items():
  shape=int(s['height']),int(s['width'])
  rr=[a['reader'] for a in assigned if a['scan']==n];assert len(rr)==2
  rows=[d for d in spans if d['scan']==n]
  a,b=[mask([d for d in rows if d['reader']==r],shape) for r in rr]
  sites=mask([z for z in regions if z['scan']==n],shape)
  both=a&b;either=a|b
  uncovered.extend(holes(sites&~either,n));outside.extend(holes(~(sites|either),n))
  for r,m in zip(rr,[a,b]):
   for d in holes(m&~both,n):singles.append(dict(**d,only_reader=r))
  coverage.append(dict(scan=n,panel=s['yale_label'],readers=' '.join(rr),raw=sum(d['scan']==n for d in raw),windows=len(rows),edge=sum(classify(d)=='edge' for d in rows),gaps=sum(bool(d['gap_px']) for d in rows),both_px=both.sum(),one_px=(either&~both).sum(),local_unboxed_px=(sites&~either).sum(),outside_px=(~(sites|either)).sum(),status='main levels inspected, partial stroke detail',limits='limits.md#s'+n,reports=' '.join(d['reports'] for d in ledger if d['reader'] in rr)))
 write('coverage.csv',coverage);write('unboxed.csv',uncovered);write('outside.csv',outside);write('single.csv',singles)
 print(len(raw),len(spans),len(lines),len(uncovered),len(outside),len(singles),Counter(d['held'] for d in prov))
if __name__=='__main__':collect()
