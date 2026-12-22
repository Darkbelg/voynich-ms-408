from ..model import HERE,book,rows,table,write,PARTS
import hashlib,csv,math
from itertools import groupby
from statistics import mean
from collections import defaultdict, Counter
OUT=HERE/'labels16'
ROOT=HERE.parents[2]
def edition():
 if hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78':return book()
 from ..carry.previous import pages
 return pages('edition15')
def tags(z):
 return tuple(tuple(m[2] or m[1] for m in a.ms) if a.codes else None for a in z)
def bounds(z):
 return tuple(f(a.box[i] for a in z) for i,f in enumerate((min,min,max,max)))
def inside(a,b):
 x,y,u,v=a.box
 l,t,r,d=b
 return 2*l<=x+u<=2*r and 2*t<=y+v<=2*d
def target(rr):
 a=defaultdict(list)
 with (ROOT/'analysis/plant-label-index/index.csv').open() as f:
  for t in csv.DictReader(f):
   s=int(t['source_scan'])
   if t['box']=='-' or s in PARTS:continue
   b=tuple(map(int,t['box'].split(',')))
   z=[r.sites for r in rr[s] if r.kind=='label' and any(inside(a,b) for a in r.sites)]
   if len(z)==1 and all(inside(a,b) for a in z[0]):
    a[s,z[0][0].ink].append((int(t['id']),tuple(map(int,t['source_box'].split(','))),t['confidence']))
 return a
def pkey(z):
 return tuple(a.codes for a in z)
def box(z):
 return ' '.join(map(str,bounds(z)))
def lines(rr):
 for s,grp in rr.items():
  if s in PARTS|{129,130} or not 3<=s<=206:continue
  for r in grp:
   if r.kind!='line' or r.bad or r.unsure:continue
   for _,g in groupby(r.sites,key=lambda a:a.seg):
    x=list(g)
    yield s,r,x
def prep(ps):
 rr=rows(ps)
 obj=target(rr)
 idx=defaultdict(list)
 for s,g in rr.items():
  if s in PARTS:continue
  for r in g:
   if r.kind!='label' or not 3<=len(r.sites)<=14 or None in tags(r.sites):continue
   idx[pkey(r.sites)].append((s,r,obj[s,r.sites[0].ink]))
 print('unique',len(idx),'labels',sum(map(len,idx.values())))
 data=[]
 for s,r,x in lines(rr):
  if r.n in ps[s-1].get('detachedRows',[]):continue
  p=ps[s-1]
  n=len(x)
  for i in range(n-2):
   for j in range(i+3,min(n,i+14)+1):
    y=x[i:j]
    k=pkey(y)
    if k not in idx:continue
    intervals=[v.box[0]-u.box[2] for u,v in zip(x,x[1:])]
    if max(intervals[i:j-1])>150:break
    def d(a):return intervals[a] if 0<=a<n-1 else ''
    def c(a):return '/'.join(p['evidence'][x[a].idx][:2]) if 0<=a<n-1 else 'edge'
    data.append(dict(scan=s,row=r.n,first=y[0].ink,last=y[-1].ink,length=j-i,prefix=x[i-1].ink if i else '',suffix=x[j].ink if j<n else '',
        outerL=d(i-2),left=d(i-1),innerL=d(i),innerR=d(j-2),right=d(j-1),outerR=d(j),maxinside=max(intervals[i:j-1]),
        bookL=c(i-1),bookR=c(j-1),mid=' '.join(c(m) for m in range(i,j-1)),box=box(y),exact=' '.join(str(a.sites[0].ink) for t,a,o in idx[k] if tags(a.sites)==tags(y)),labels=' '.join(str(a.sites[0].ink) for _,a,o in idx[k]),key=k,sites=y))
 return idx,data
def url(s,a):
 return f"{HERE.parent}/index.html?divisions#{s}/{a.ink}/{a.ms[0][3]}"
def dist(a,b):
 x,y,u,v=a
 l,t,r,d=b
 return math.hypot(max(x-r,l-u,0),max(y-d,t-v,0))
def center(a,b):
 return math.hypot((a[0]+a[2]-b[0]-b[2])/2,(a[1]+a[3]-b[1]-b[3])/2)
def contrast(t):
 scores=[]
 for k,rival in [('left','outerL'),('left','innerL'),('right','innerR'),('right','outerR')]:
  if t[k]=='' or t[rival]=='' or max(t[k],t[rival])>150: return ''
  scores.append((int(t[k]>t[rival])+int(t[k]>=t[rival]))/2)
 return mean(scores)
def valid(t):
 return '' not in (t['left'],t['right']) and max(t['left'],t['right'])<=150
def encl(t):
 return int(min(t['left'],t['right'])>max(0,t['maxinside'])) if valid(t) else ''
def fixed(t):
 return int(min(t['left'],t['right'])>=15>t['maxinside']) if valid(t) else ''
def single(t):
 return int(all(t[k].startswith('space') for k in ('bookL','bookR')) and set(t['mid'].split())=={'none/joined'}) if valid(t) else ''
def obs(t,ps):
 return dict(**{k:v for k,v in t.items() if k not in ('sites','key')},folio=ps[t['scan']-1]['label'],book=url(t['scan'],t['sites'][0]),
      original=ps[t['scan']-1]['yale'],photo=str(ROOT/ps[t['scan']-1]['source']),contrast=contrast(t),enclosed=encl(t),fixed=fixed(t),single=single(t))
def analyse(ps,idx,data):
 labels=defaultdict(list)
 sources=[]
 for z in idx.values():
  for s,a,o in z:
   if len(o)!=1:continue
   id,b,confidence=o[0]
   labels[s].append((id,b,confidence,a))
   sources.append(dict(scan=s,id=id,confidence=confidence,draw=' '.join(map(str,b)),first=a.sites[0].ink,last=a.sites[-1].ink,
     label=box(a.sites),book=url(s,a.sites[0]),photo=str(ROOT/ps[s-1]['source']),original=ps[s-1]['yale']))
 write(OUT/'object.tsv',sources)
 local=[]
 for t in data:
  s=t['scan']
  for id,b,c,a in labels[s]:
   if str(a.sites[0].ink) not in t['labels'].split():continue
   other=[bb for oid,bb,_,_ in labels[s] if oid!=id]
   def rank(fn):
    d0=fn(b,bounds(t['sites']))
    if not other:return ''
    return mean((int(v>d0)+int(v>=d0))/2 for v in [fn(bb,bounds(t['sites'])) for bb in other])
   local.append(dict(id=id,source=a.sites[0].ink,confidence=c,equal=int(tags(t['sites'])==tags(a.sites)),distance=round(dist(b,bounds(t['sites'])),1),
    rank=rank(dist),centerrank=rank(center),controls=len(other),**obs(t,ps)))
 write(OUT/'local.tsv',local)
 summary=[]
 for equality in ('exact','pooled'):
  for level in ('all','clear','except42','singleface'):
   z=[t for t in local if (equality=='pooled' or t['equal']) and t['rank']!='' and (level=='all' or (level=='clear' and t['confidence']=='clear') or (level=='singleface' and t['scan'] not in {162,178,180}) or (level=='except42' and t['id']!=42))]
   for section in ('any','whole','enclosed','else','shift','near','far'):
    subset=[t for t in z if section=='any' or (section=='whole' and t['single']==1) or (section=='enclosed' and t['enclosed']==1)
     or (section=='else' and t['enclosed']==0) or (t['contrast']!='' and (section=='shift' or (section=='near' and t['rank']>.5) or (section=='far' and t['rank']<=.5)))]
    if not subset:continue
    def aggregate(f):
     by=defaultdict(lambda:defaultdict(list))
     for t in subset:
      if t[f]!='':by[t['scan']][t['id']].append(t[f])
     return round(mean(mean(mean(g) for g in d.values()) for d in by.values()),5) if by else ''
    summary.append(dict(equality=equality,sample=level,section=section,n=len(subset),n_drawings=len(set(t['id'] for t in subset)),n_scans=len(set(t['scan'] for t in subset)),
     raw_rank=round(mean(t['rank'] for t in subset),5),rank=aggregate('rank'),centerrank=aggregate('centerrank'),contrast=aggregate('contrast'),raw_contrast=round(mean(t['contrast'] for t in subset),5) if section in ('shift','near','far') else ''))
 write(OUT/'scores.tsv',summary)

def leads(ps,idx,data):
 positions={a.ink:a for rs in rows(ps).values() for r in rs for a in r.sites}
 bykey=defaultdict(list); byfirst=defaultdict(list)
 for t in data:
  if t['exact']:
   bykey[tags(t['sites'])].append(t)
   byfirst[t['first']].append(t)
 leads=[];adj=[]
 for t in data:
  if not t['exact'] or not valid(t):continue
  for u in byfirst[t['suffix']]:
   if not valid(u):continue
   if max(0,t['maxinside'],u['maxinside'])>=min(t['left'],t['right'],u['right']):continue
   adj.append(dict(scan=t['scan'],first=t['first'],last=t['last'],after=u['last'],m1=t['maxinside'],m2=u['maxinside'],left=t['left'],gap=t['right'],right=u['right'],
    label1=t['exact'],label2=u['exact'],book=t['bookR'],box=box(t['sites']+u['sites']),link=url(t['scan'],t['sites'][-1])))
  for k,a,b,side,other,f in [('bookL','left','prefix','L','right','outerL'),('bookR','right','suffix','R','left','outerR')]:
   if not t[k].startswith('none') or t[a]<3 or t[other]<15 or t['maxinside']>=t[a] or 'space/' in t['mid'] or t[f]=='' or t[f]>=t[a]:continue
   g=[u for u in bykey[tags(t['sites'])] if u['scan']!=t['scan'] and valid(u)]
   hits=[u for u in g if fixed(u)]
   if len(hits)<2:continue
   matched=[u for u in g if tags([positions[u[b]]])==tags([positions[t[b]]])]
   leads.append(dict(side=side,hidden=t[a],other=t[other],hits=len(hits),controls=len(g),matched=len(matched),matched_hits=sum(map(fixed,matched)),
    witness=hits[0]['first'],**obs(t,ps)))
 write(OUT/'leads.tsv', sorted(leads,key=lambda t:(-t['hidden'], -t['length'],t['first'])))
 write(OUT/'adjacent.tsv',adj)
 cases=[]
 for t in data:
  for ref in ('129030001','163105001','180102001'):
   if ref not in t['exact'].split():continue
   cases.append(dict(label=ref,adjacent=' '.join('+'.join(f) if f else '?' for f in tags([positions[t['suffix']]])) if t['suffix'] else '',**obs(t,ps)))
 write(OUT/'copies.tsv',cases)
 pairs=[]
 for id,side in [(61015008,'G2'),(60010003,'G64'),(204042011,'G3')]:
  k=next(tags(t['sites']) for t in data if t['first']==id and t['exact'])
  g=[t for t in bykey[k] if t['scan']!=id//1000000 and t['suffix'] and tags([positions[t['suffix']]])==((side,),) and valid(t)]
  pairs.extend(dict(target=id,**obs(t,ps)) for t in g)
  print(id,len(g),sum(t['right']>=15 for t in g),sum(single(t) for t in g),sum(t['bookR'].startswith('space') for t in g))
 write(OUT/'next.tsv',pairs)
 print(Counter(t['book'] for t in adj),len(leads))
if __name__=='__main__':
 ps=edition();idx,data=prep(ps)
 analyse(ps,idx,data)
 leads(ps,idx,data)
