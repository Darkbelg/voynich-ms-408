from local import *
from collections import Counter,defaultdict
import re
def area_outside(b,prior):
 parts=[b]
 for a in prior:
  if not intersect(a,b):continue
  new=[]
  for t in parts:
   q=intersect(a,t)
   if q is None:new.append(t);continue
   x,y,X,Y=t;l,h,L,H=q
   new.extend(v for v in [(x,y,l,Y),(L,y,X,Y),(l,y,L,h),(l,H,L,Y)] if area(v))
  parts=new
  if not parts:break
 return sum(map(area,parts))
def embedded(w):
 return tuple(int(w['crop_'+k]) for k in ('x0','y0','x1','y1'))
def filebox(p):return tuple(map(int,p.stem.split('_')[-4:]))
out=[];mapping=[];lines=defaultdict(list);work=defaultdict(list)
windows={w['id']:w for w in read('windows.tsv')}
checks=[];assignment=[];ledger=[];logs=[];notes=defaultdict(list);links=[]
prev=defaultdict(list)
for r in read('../spans.tsv'):prev[r['panel']].append(box(r))
def record(f,png,r,idx,name,d):
 b=box(r);p=r['panel'];s=int(r['scan'])
 if d=='r09' and name=='D28' and b[2]==1599:
  r['x1']='1595';b=box(r)
 if d=='r10' and name in ('D32','D33') and b[2]>2780:
  r['x1']='2780';b=box(r)
 assert list(r)==H.split() and r['reader']==d and int(panels[p]['scan'])==s and s in dev and r['observed'] and r['status']
 assert int(r['order'])>0 and (not r['gap_px'] or int(r['gap_px'])>=0)
 assert intersect(safe(p),b)==b and b[0]<b[2] and b[1]<b[3],(f,idx,b)
 if intersect(filebox(png),b)!=b:checks.append((f,idx,b))
 out.append(r)
 mapping.append([len(out)+1,f,idx,png,name,area_outside(b,prev[p]),area(b)])
 lines[(s,p,d,r['line'])].append((b,len(out)+1,int(r['order'])))
 work[name,d].append((b,len(out)+1))
H='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
for n in range(1,11):
 d=f'r{n:02}';side='preceding' if n in [4,8] else 'following'
 for b in sorted(Path(d).glob('?-guide.tsv')):
  t=b.name[0];guide=read(b);f=Path(d)/(t+'.tsv');doc=f.with_suffix('.md')
  assert doc.stat().st_size>0
  data=read(f);counts=Counter(r['line'].split('.')[0] for r in data)
  for pos,w in enumerate(guide,1):
   name=w['id'];assert windows[name]==w
   assert name in doc.read_text() or counts[name],(doc,name)
   notes[name].append((d,doc))
   assignment.append([d,t,pos,name,w['scan'],w['panel'],*box(w),counts[name]])
  seq=list(dict.fromkeys(r['line'].split('.')[0] for r in data))
  assert seq==[w['id'] for w in guide if counts[w['id']]],(f,seq)
  for i,r in enumerate(data,2):
   name=r['line'].split('.')[0];w=windows[name];assert w['panel']==r['panel'] and name in seq
   record(f,Path(w['crop']),r,i,name,d)
  ledger.append([d,'/root/'+d,'low','resumed original',t,b,'saved',len(data),'increasing x',side,sum(bool(r['gap_px']) for r in data),f,doc])
  logs.append(f'|{d}|[{t}]({b})|[{len(data)} spans]({f})|[{side}]({doc})|')
leadfiles=sorted(Path('lead').glob('*.png'))
leadmap={f'L{i+1:02}':next(f for f in leadfiles if f.name.startswith(s)) for i,s in enumerate(['176_360','176_370','177_1180','177_1210','179_','180_','181_','182_','162_','164_'])}
lead=read('lead/spans.tsv')
for i,r in enumerate(lead,2):
 name=r['line'].split('.')[0]
 record('lead/spans.tsv',leadmap[name],r,i,name,'lead')
ledger.append(['lead','team 05','high','lead','L','lead/read.py','saved',len(lead),'increasing x','no measurements',0,'lead/spans.tsv','lead/report.md'])
assert not checks,checks[:6]
save('ledger.csv','reader task effort context pass guide status spans traversal gap_side gaps raw notes',ledger)
save('assignment.csv','reader pass position window scan panel x0 y0 x1 y1 span_count',assignment)
save('spans.tsv',H,[r.values() for r in out])
save('locator.tsv','export_row raw_file raw_row native_crop window outside_v1_px2 box_px2',mapping)
segments=[]
for k,v in lines.items():
 assert len({t[2] for t in v})==len(v),k
 a=tuple(op(t[0][i] for t in v) for i,op in enumerate([min,min,max,max]))
 segments.append([*k,*a,len(v),' '.join(str(t[1]) for t in v)])
save('lines.tsv','scan panel reader line x0 y0 x1 y1 spans export_rows',segments)
# Compare only within the assigned window. Keep every alternate curation and local row ID.
cov=[];one=[];paired=[];panel=defaultdict(list)
for name,w in windows.items():
 (d1,f1),(d2,f2)=notes[name]
 assert int(d1[1:])%2 and int(d2[1:])==int(d1[1:])+1
 a=work[name,d1];b=work[name,d2]
 joint=set();unmatched=Counter()
 for u,v,d in [(a,b,d1),(b,a,d2)]:
  for q,i in u:
   cand=[]
   for z,j in v:
    # Within 26px in vertical centre and covering half the shorter x interval.
    if abs(q[1]+q[3]-z[1]-z[3])<=52 and 2*(min(q[2],z[2])-max(q[0],z[0]))>=min(q[2]-q[0],z[2]-z[0]):
     cand.append(j)
   if cand:
    joint.add(i)
    if d==d1:paired.append([name,w['scan'],w['panel'],i,*q,' '.join(map(str,cand))])
   else:
    unmatched[d]+=1
    one.append([name,w['scan'],w['panel'],d,i,*q,out[i-2]['line'],out[i-2]['status']])
 mark='both inspected, projections only in r04' if name=='E18' else 'both recorded' if a and b else 'one recorded' if a or b else 'inspection only'
 cov.append([name,w['scan'],w['panel'],*box(w),mark,d1,len(a),unmatched[d1],d2,len(b),unmatched[d2],len(joint),f1,f2,w['crop']])
 panel[int(w['scan'])].append((name,mark,len(a)+len(b),sum(unmatched.values())))
save('windows-coverage.csv','window scan panel x0 y0 x1 y1 status first spans_first no_match_first second spans_second no_match_second matched_records notes_first notes_second crop',cov)
save('paired.tsv','window scan panel first_row x0 y0 x1 y1 second_rows',paired)
save('single.tsv','window scan panel reader export_row x0 y0 x1 y1 line status',one)
remaining_one=[]
allboxes=defaultdict(list)
for i,r in enumerate(out,2):
 if r['reader']!='lead':allboxes[r['reader'],r['panel']].append((i,box(r)))
for name,scan,p,d,i,x,y,X,Y,line,status in one:
 n=int(d[1:]);d2='r%02d'%(n+1 if n%2 else n-1)
 q=(x,y,X,Y)
 other=allboxes[d2,p]
 possible=[j for j,z in other if abs(q[1]+q[3]-z[1]-z[3])<=52 and 2*(min(q[2],z[2])-max(q[0],z[0]))>=min(q[2]-q[0],z[2]-z[0])]
 if possible:continue
 outside=area_outside(q,[b for _,b in other])
 remaining_one.append([name,scan,p,d,i,*q,line,status,outside,area(q),'one box only' if outside==area(q) else 'overlapping boxes, rows unresolved'])
save('single-across-passes.tsv','window scan panel reader export_row x0 y0 x1 y1 line status outside_other_px2 box_px2 extent',remaining_one)
print('no nearby other across passes',len(remaining_one),Counter(r[-1] for r in remaining_one))
summary=[];sourceinfo=[]
for s in range(159,183):
 if s not in dev:
  summary.append([s,'excluded test','','','','','','','','']);continue
 ws=panel[s];src=sources[s]
 summary.append([s,'partial development',' '.join(p for p,r in panels.items() if int(r['scan'])==s),' '.join(r[0] for r in ws),sum(r[1]=='both recorded' for r in ws),sum(r[2] for r in ws),sum(r[3] for r in ws),sum(int(r['scan'])==s for r in lead),source(s),'continuation.tsv'])
 sourceinfo.append([s,src['institution'],src['image_id'],src['date'],src['date_basis'],src['width'],src['height'],src['sha256'],source(s),src['original_url']])
 names=' '.join(f"[{n}]"+"("+windows[n]['crop']+")" for n,_,_,_ in ws)
 links.append(f"|{s}|[TIFF {src['image_id']}]({source(s)}) · [Yale]({src['original_url']})|{names}|")
save('coverage.csv','scan status panels windows both_records_windows reader_spans no_match lead_spans local_source resume',summary)
save('sources.csv','scan institution image_id date date_basis width height sha256 local_source url',sourceinfo)
Path('sources.md').write_text("""# Supplement 01 · offline key

All native window crops are unscaled PNGs from the indexed Yale University Library TIFFs. The filename includes scan and original x0 y0 x1 y1. The [source table](sources.csv) gives version IDs, dimensions, SHA-256 and dates. 17 December 2026 is the local creation date used as an acquisition proxy, not a separately verified retrieval timestamp. Originals already existed. No new external sources.

Scan | Original | Native windows
---|---|---
"""+'\n'.join(links)+"""

[Additional lead windows and notes](lead/report.md). In the next table each pass links to its coordinate guide and each gap side links to the original notes.

Reader | Guide | Raw observations | Gap side and report
---|---|---|---
"""+'\n'.join(logs)+'\n')
print('total, lead, pairs, unpaired records, lines, gaps',len(out),len(lead),len(paired),len(one),len(segments),sum(bool(r['gap_px']) for r in out))
print('windows',Counter(q[7] for q in cov),'passes',Counter(m[4][0] for m in mapping))
print('new coverage cases',Counter('outside' if r[-2]==r[-1] else 'partial' if r[-2] else 'inside' for r in mapping))
print('unmatched by window',Counter(r[0] for r in one).most_common(10))
