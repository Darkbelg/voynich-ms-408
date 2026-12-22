"""Join the two independently bounded layers. No equality follows from overlap."""
import sys,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
L=D/'ledger'
maps=json.loads((D/'maps.json').read_text())
raw=(D/'retrieval/data.js').read_text()
keys=[tuple(k) for k in json.loads(raw.split('const keys = ')[1].split(';')[0])]
hits=[json.loads(line.rstrip(',')) for line in raw.split('const rows = [\n')[1].split('];')[0].splitlines()]
assert keys==[(p['n'],r['id']) for p in pages for r in maps[str(p['n'])]]
links={k:[(keys[v//10001],v%10001) for v in vs[:3]] for k,vs in zip(keys,hits)}
sites=defaultdict(list)
records=read(D/'occurrences.csv',',')
initial=read(L/'opening.csv',',')+read(D/'inspection/before.csv',',')+read(D/'turns/before.csv',',')+read(D/'outlines/before.csv',',')+read(D/'outlines/pool/before.csv',',')+read(D/'recuts/before.csv',',')+read(D/'middles/before.csv',',')+read(D/'middles/outer/before.csv',',')
current={r['link']:r for r in records}
assert all(current[r['link']]==r for r in initial)
for r in records:sites[int(r['scan'])].append((rect(r),r['link'].split('#entry/')[1],r['role']))
warnings=defaultdict(list)
for r in read(A/'../01-orientation/all/physical-repeats.csv',','):
 if r['role']=='partial':warnings[int(r['scan'])].append(rect(r))
# The combined review supersedes the reference chosen within the earlier six-scan subset.
combined=A/'../01-orientation/all'
repeat_ids={r['id'] for r in read(combined/'repeats.csv',',')}
for r in read(combined/'regions.csv',','):
 if r['id'] in repeat_ids:warnings[int(r['scan'])].append(rect(r))
warnings[115].append([0,1033,75,1679]);warnings[129].append([0,770,353,2370])
def area(b):return (b[2]-b[0])*(b[3]-b[1])
def common(b,c):
 return max(0,min(b[2],c[2])-max(b[0],c[0]))*max(0,min(b[3],c[3])-max(b[1],c[1]))
def register():
 info={}
 for p in pages:
  n=p['n'];zones={z['id']:z for z in p['regions']}
  for r in maps[str(n)]:
   b=r['b'];z=zones.get(r.get('zone'),{})
   repeat=bool(z.get('duplicate') or re.search(r'duplicate|repeat(ed)? (of|view|exposure)|neighbou?ring (folio|leaf|page)|facing (leaf|page)|adjacent (leaf|page)|other (leaf|folio|page|exposure)|visible again beneath|underlying (?:leaf(?! excluded)|sheet)|clipped exposed leaf|through (a |the )?(hole|aperture)',r.get('note',''),re.I)) or any(common(b,c)for c in warnings[n])
   direct=[];overlap=[]
   for c,key,role in sites[n]:
    q=common(b,c)
    if q>=.6*max(area(b),area(c)):direct.append(key)
    elif q>.2*min(area(b),area(c)):overlap.append(key)
   state='close' if direct else 'part' if overlap else 'open'
   info[n,r['id']]=[state,direct,overlap,int(repeat),[]]
 for k,v in info.items():
  if v[3]:continue
  for j,score in links[k]:
   if abs(j[0]-k[0])<5 or info[j][3] or score<8300:continue
   if (k,score) in links[j]:v[4].append([*j,score])
 return info
info=register()
summary={}
with open(L/'inventory.csv','w') as f,open(L/'scans.csv','w') as g:
 w=csv.writer(f);w.writerow('scan box review coverage close partial exposure_warning mutual_suggestions link'.split())
 o=csv.writer(g);o.writerow('scan boxes manual automatic weak close partial open warnings reciprocal selections'.split())
 for p in pages:
  n=p['n'];counts=Counter()
  for r in maps[str(n)]:
   k=r['id'];state,direct,partial,warn,candidates=info[n,k]
   mode='weak' if r.get('weak') else 'automatic' if r.get('zone') else 'manual'
   counts.update([mode,state]);counts['warnings']+=warn;counts['reciprocal']+=bool(candidates)
   w.writerow([n,k,mode,state,' '.join(direct),' '.join(partial),warn,' '.join(f'{a}/{b}@{s}'for a,b,s in candidates),f'../index.html#map/{n}/{k}'])
  o.writerow([n,len(maps[str(n)]),*[counts[k]for k in 'manual automatic weak close part open warnings reciprocal'.split()],len(sites[n])])
  summary[n]=counts
print(sum(summary.values(),Counter()))
(L/'index.js').write_text('const ledger='+save({n:[info[n,r['id']] for r in maps[str(n)]]for n in summary})+';\n')
