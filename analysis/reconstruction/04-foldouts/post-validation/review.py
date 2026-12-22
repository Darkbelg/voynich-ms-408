"""Show filed line endpoints and closest lead route for manual checking."""
from pathlib import Path
import collections,csv,sys,statistics
root=Path(__file__).parent
def routes():
 groups=collections.defaultdict(dict)
 for line in (root/'lead/routes.txt').read_text().splitlines():
  if line.startswith('#'):continue
  if len(line.split())==2:
   scan,group=line.split();i=0
  else:
   i+=1
   groups[scan][group+str(i).zfill(2)]=tuple(map(int,line.split()))
 return groups
def corrected(path,row):
 # Only the two substitutions specified by reader 01 in corrections.md.
 if path.parent.name=='01' and path.name=='139.tsv' and row['order']=='1':
  if row['line']=='R9' and row['x0']=='1994':
   row['line']='R51'
  if row['line']=='R27' and row['x0']=='NaN':
   row.update(x0='958',observed='triangular eye shaft to oval, paired stems two high eyes, open cup, open cup, stacked eyes, falling eye')
 return row
def get_lines(path):
 rows=collections.defaultdict(list)
 with path.open() as f:
  for row in csv.DictReader(f,delimiter='\t'):
   corrected(path,row);rows[row['line']].append(row)
 return rows
def fit(r,box):
 a,b,c,d=box
 x,y,u,v=(int(r[k]) for k in ('x0','y0','x1','y1'))
 mid=(x+u)/2
 return abs((y+v)/2-(b+(d-b)*max(0,min(1,(mid-a)/(c-a)))))+max(a-mid,mid-c,0)*.55
def sequence(rows):
 return sorted(rows,key=lambda r:int(r['x0']))
def closest(rows,guides):
 return min(guides,key=lambda rt:statistics.mean(fit(r,guides[rt]) for r in rows))
if __name__=='__main__':
 for name in sys.argv[1:]:
  path=Path(name); guides=routes()[path.stem[:3]]
  print(name)
  for line,rows in get_lines(path).items():
   rs=sequence(rows); l,r=rs[0],rs[-1]
   route=closest(rs,guides);box=guides[route]
   def end(t):return (int(t['y0'])+int(t['y1']))//2
   print(f"{line:9} {len(rs):2} {l['x0']:>4},{end(l):4}-{r['x1']:>4},{end(r):4} {route:9} {max(fit(t,box) for t in rs):3.0f}")

# Number of original leading spans replaced, per reader 06 corrections.md.
prefixes={'147':{'R26':5,'R27':5,'R28':5,'R29':6,'R30':6,'R31':8},'148':{'R13':5,'R14':3,'R15':6,'R16':6,'R17':4,'R18':5}}
def accounts(folder,n):
 path=folder/(n+'.tsv')
 fresh=folder/(n+'-recheck.tsv')
 def grouped(file):
  result=collections.defaultdict(list)
  for i,t in enumerate(csv.DictReader(file.open(),delimiter='\t'),2):
   corrected(file,t);result[t['line']].append((file,i,t))
  return result
 original=grouped(path)
 revised=grouped(fresh) if fresh.exists() else {}
 for line,data in original.items():
  if line not in revised:
   yield from data
   continue
  removed=prefixes[n][line];new=revised.pop(line)
  yield from new
  for j,(file,i,t) in enumerate(data[removed:],len(new)+1):
   t['order']=str(j)
   if j==len(new)+1:t['gap_px']=''
   yield file,i,t
 for data in revised.values():yield from data
