"""Preserve independent votes, including conflicts. Attach to original locations."""
from pairing import *
import re
EDGE='AODUXSBCTZ'
alph=[EDGE,'NRLPHT',EDGE,'KFJI']
def collect(pattern,expected):
 files={};votes={};name={}
 for file in sorted((T/'readings').glob(pattern+'.txt')):
  for line in file.read_text().splitlines():
   if not line.strip():continue
   j,*codes=line.split();j=int(j)
   assert j not in files and j in expected,(file,j)
   assert len(codes)==(12 if j==704 else 30),(file,j,len(codes))
   files[j]=file.stem
   for k,c in enumerate(codes,1):
    assert len(c)==4 and all(ch in letters+'?' for ch,letters in zip(c,alph)),(file,j,k,c)
    votes[j,k]=c
  assert file.with_suffix('.md').exists(),file
 assert set(files)==expected,sorted(expected-set(files))
 return files,votes
def record():
 primary,a=collect('r*',set(range(1,705)))
 audit,b=collect('v*',set(map(int,(T/'audit.txt').read_text().split())))
 counts=defaultdict(Counter)
 out=[]
 for r in rows:
  sheet,item,n=[int(r[k])for k in ('sheet','item','scan')]
  key=(sheet,item)
  vote=a[key];other=b.get(key,'')
  r.update(reader=primary[sheet],profile=vote,reader2=audit.get(sheet,''),second=other,split='test' if n in test else 'fit')
  c=counts[n];c[vote[-1]]+=1;c['read']+=1;c['audit']+=bool(other);c['conflicts']+=bool(other and vote!=other)
  out.append([n,r['box'],sheet,item,primary[sheet],vote,r['reader2'],other])
 with open(T/'observations.csv','w')as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 with open(T/'scans.csv','w')as f:
  w=csv.writer(f);w.writerow('scan read usable cut combined drawing uncertain audit conflicts split link'.split())
  for n in range(1,214):
   c=counts[n]
   w.writerow([n,*[c[k]for k in ['read','K','F','J','I','?','audit','conflicts']],('test'if n in test else 'fit')if c['read']else '',f'../index.html#inventory/{n}/profiles'])
 with open(T/'agreement.csv','w')as f,open(T/'confusion.csv','w')as g:
  w=csv.writer(f);w.writerow('field total same_including_unknown both_resolved same_resolved first_only second_only neither'.split())
  z=csv.writer(g);z.writerow(['field','first','second','n'])
  for k,label in enumerate(['left','pair','right','condition','three','four']):
   def field(t):return t[k]if k<4 else t[:k-1]
   def ok(t):return '?' not in t and not ((k==1 and t=='T')or (k>=4 and t[1]=='T'))
   c=Counter((field(a[j]),field(b[j]))for j in b)
   for (u,v),freq in sorted(c.items()):z.writerow([label,u,v,freq])
   totals=Counter((ok(u),ok(v))for j in b for u,v in [(field(a[j]),field(b[j]))])
   same=sum(v for (x,y),v in c.items()if x==y)
   same_clear=sum(v for (x,y),v in c.items() if x==y and ok(x))
   w.writerow([label,len(b),same,totals[True,True],same_clear,totals[True,False],totals[False,True],totals[False,False]])
 print(sum(counts.values(),Counter()))
 (T/'data.js').write_text('const outlineRows='+save(out)+';')
if __name__=='__main__':record()
