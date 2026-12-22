import csv,collections,pathlib,sys
D=pathlib.Path('.')
S=set(range(1,119))-set(range(37,43))-set(range(83,89))
with open('../../../../index.csv') as f: idx={int(r['order']):r for r in csv.DictReader(f) if int(r['order']) in S}
with open('../../08-concordance/mapping/groups.csv') as f: boxes={(int(r['scan']),r['box']):tuple(map(int,[r[k] for k in ('x0','y0','x1','y1')])) for r in csv.DictReader(f) if int(r['scan']) in S}
def rows(path):
 with open(path) as f:
  t=csv.reader(f,delimiter='\t',quoting=csv.QUOTE_NONE)
  head=next(t)
  for i,r in enumerate(t):
   assert len(r)==len(head) and all(r),(path,i,r)
   yield r
def collect(tag):
 return sorted((r for i in range(11) for r in rows('raw/r%d-%s.tsv'%(i,tag))),key=lambda r:int(r[0]))
def write(tag,records):
 head=open('raw/r0-'+tag+'.tsv').readline()
 with open(tag+'.tsv','w') as f:
  f.write(head)
  for r in records:f.write('\t'.join(r)+'\n')
R=collect('review')
E=collect('edits')
print('missing', sorted(S-set(int(r[0]) for r in R)),len(R))
extra=[r for r in rows('raw/second114.tsv') if r[2] in 'G2.45 G2.47 G2.48 G2.17 G4.14 G2.30 G2.31'.split()]
extra.append('114\tdraw\tG1.22\t1826\t2533\t1942\t2598\t180\tLow round and smaller strokes leading to high hooked end.\tUpper dark lobe at left assigned to crossing in G1.21. Narrow gap left open.'.split('\t'))
for r in E:
 if r[0]=='114' and r[2]=='G1.21': r[3]='1919'
for r in R:
 for old,new in [('Thin sliver of next page through x2812 repeats fragments and is not grouped.', 'Thin sliver at right repeats fragments. Only clearer ones boxed.'),('Clipped left exposure unassessed.', 'Two clipped ends on facing page retained as context.'),('Second number on protruding next leaf left out.', 'Second number on protruding next leaf marked as context.'),('Left sliver unassigned.', 'Left strip retained as partial repeats.'),('Exposed adjacent foliation at right unassigned.', 'Exposed adjacent foliation at right marked as context.'),('Excluded adjacent leaf from additions.', 'Gutter fragments repeat the outer arc on 114. Context only.')]:
  r[2]=r[2].replace(old,new)
E=sorted(E+extra+list(rows('raw/margins.tsv')),key=lambda r:int(r[0]))
seen=collections.defaultdict(list)
for r in E:
 n=int(r[0]);act,b=r[1:3]; x,y,X,Y=map(int,r[3:7])
 assert n in S-{3} and act in ['draw','exclude'] and r[7] in ('0','90','180','270') and 0<=x<X<=int(idx[n]['width']) and 0<=y<Y<=int(idx[n]['height']),r
 if b=='-':assert act=='draw';continue
 for j in b.split():
  assert (n,j) in boxes,(n,j)
  a,c,e,f=boxes[n,j]
  if act=='exclude':assert b==j and (x,y,X,Y)==(a,c,e,f),r
  seen[n,j].append(r)
  
print('Multiple',[(k,[r[2] for r in v]) for k,v in seen.items() if len(v)>1 and (len(set(r[2] for r in v))>1 or any(r[1]=='exclude' for r in v))])
print('counts',len(boxes),len(E),len(seen),len(boxes)-len(seen)+sum(r[1]=='draw' for r in E),collections.Counter(r[1] for r in E),collections.Counter(r[7] for r in E),sum(r[2]=='-' for r in E),len(set(r[0] for r in E)))
assert len({(r[0],*r[3:7]) for r in E})==len(E)
for k,v in seen.items():
 a,c,e,f=boxes[k]
 assert any(min(int(r[5]),e)>max(int(r[3]),a) and min(int(r[6]),f)>max(int(r[4]),c) for r in v), (k,v)
 if len(v)>1:assert all(r[1]=='draw' for r in v)
print('split refs',sum(len(v)>1 for v in seen.values()),'consolidated',sum(len(r[2].split())>1 for r in E))
if 'save' in sys.argv:
 assert sorted(S)==[int(r[0]) for r in R]
 write('review',R);write('edits',E)
 with open('sources.tsv','w') as f:
  f.write('scan\tfolio\tlocal\tyale\tsha256\n')
  for n,r in sorted(idx.items()):
   p='../../../../'+r['file']
   assert pathlib.Path(p).is_file()
   f.write('\t'.join([str(n),r['yale_label'],p,r['yale_original_url'],r['sha256']])+'\n')
