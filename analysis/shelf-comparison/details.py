"""Exploratory searches. See followup.md. Keep unresolved ink unresolved."""
from openings import *
segments={(p['scan'],n):[m for r in runs for m in r[5]] for p in pages for n,k,runs in p['lines']}
herb={s for s,n in Counter(int(x['scan']) for x in read(D/'matrix/yale.tsv') if x['id'].startswith('H')).items() if n==1}
hits=[]
for n,j in [(101,0),(102,3)]:
 label=segments[179,n][j:]
 q=match(label,0,len(label),'group')
 for (s,r),m in segments.items():
  if s not in herb:continue
  for i in range(len(m)-len(q)+1):
   if match(m,i,len(q),'group')==q:hits.append([n,j,s,r,int((s,r) in rows),*place(m,i,len(q))])
 h=[x for x in hits if x[0]==n];print(n,q,len(h),len(set(x[2] for x in h)),[x for x in h if x[2]==169])
table('label-search.tsv','label skipped scan row line offset first part last endpart box',hits)
faces=[85,89,93,97,101,105,109,113,118,123,127,131]
labels=[segments[121,n] for n in faces]
print('faces',[(n,len(m),bool(match(m,0,len(m),'group'))) for n,m in zip(faces,labels)])
# All 12 possible locations of the two singletons. Reflection reverses pair order.
def subs(m,k):
 return {w for i in range(len(m)-k+1) if (w:=match(m,i,k,'group'))}
out=[]
for pivot in range(12):
 for i in range(1,6):
  a=(pivot-i)%12;b=(pivot+1+i)%12
  x,y=labels[a],labels[b]
  shared=max([0]+[k for k in range(1,min(len(x),len(y))+1) if subs(x,k)&subs(y,k)])
  out.append([pivot+1,(pivot+1)%12+1,a+1,b+1,faces[a],faces[b],shared,int(shared==len(x)==len(y))])
table('faces.tsv','single1 single2 left right left_segment right_segment longest_shared full',out)
print('folds',[(k,sum(x[-2]>=k for x in out),max(sum(x[-2]>=k for x in out if x[0]==p) for p in range(1,13))) for k in (2,3,4,5)])
visual={184:[1,5,9,12,14,17,20,21,27,30,33,37,39,43],185:[1,5,10,12,16,19,22,27,30,34,36,39,43]}
notes=[]
for (s,r),m in sorted(rows.items()):
 if s not in visual: continue
 notes.append([s,r,int(r in visual[s]),stars.get((s,r),'-'),int(m[0][1]=='G7'),sum(x[1]=='G7' and not x[4] for x in m),box(m[:3])])
table('alignment.tsv','scan row visual previous initial7 count7 box',notes)
print('alignment',[x for x in notes if x[2]!=x[3]])
for s in visual: print(s,Counter((x[2],x[5]>0) for x in notes if x[0]==s))
later=[]
for a,b in [(1,20),(20,40),(1,40)]:
 for v in [1,0]:
  lines=[rows[s,r] for (s,r),star in stars.items() if s not in visual and star==v and match(rows[s,r],0,b,'group') and rows[s,r][0][1]!='G7']
  later.append([a+1,b,v,len(lines),sum(any(x[1]=='G7' for x in m[a:b]) for m in lines)])
table('internal.tsv','from to star eligible with7',later)
print(later)
# Keep the same denominator in both columns. Compare within pages and in clearer subsets.
by=[]; obs=[]
for (s,r),v in stars.items():
 m=rows[s,r]
 if s in visual or not match(m,0,40,'group') or m[0][1]=='G7':continue
 g=[x for x in m[20:40] if x[1]=='G7']
 obs.append([s,r,v,int(next(a for a in read(D/'line-cues.tsv') if int(a['scan'])==s and int(a['row'])==r)['clear']),int(any(x[1]=='G7' for x in m[1:20])),int(bool(g)),' '.join(str(x[0]) for x in g),box(m[20:40])])
table('windows40.tsv','scan row star clear early late ink_late box',obs)
for clear in (0,1):
 b=[]
 for s in sorted({x[0] for x in obs}):
  a=[x for x in obs if x[0]==s and x[3]>=clear]
  z=[(len(k),sum(x[4] for x in k),sum(x[5] for x in k)) for v in (1,0) for k in [[x for x in a if x[2]==v]]]
  b.append([clear,s,*z[0],*z[1]])
 by+=b
 print('40 positions',clear,np.sum([x[2:] for x in b],axis=0),'directions',Counter(np.sign(x[4]*x[5]-x[7]*x[2]) for x in b if x[2] and x[5]))
table('within.tsv','clear_only scan starred early late unstarred early_unstarred late_unstarred',by)
for s,r in [(183,33),(183,35),(191,30),(191,34),(200,45),(200,47)]:
 print(s,r,match(rows[s,r],0,9,'variant'))
