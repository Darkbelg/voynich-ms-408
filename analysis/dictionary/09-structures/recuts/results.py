from panels import *
rows=read(T/'observations.csv',',')
def more(c):return bool(set('TBLR')&set(c))
def divided(c):return c[-1:].isdigit()
def flags(r):return r['prior']+r['second']
def control(r):return set(flags(r))=={'K'}
def measures(records):
 return [len(records),sum(more(r['vote'])for r in records),sum(divided(r['vote'])for r in records),sum(r['vote']=='N'for r in records),sum(r['vote']=='?'for r in records)]
if __name__=='__main__':
 with open(T/'warnings.csv','w')as f:
  wr=csv.writer(f);wr.writerow('prior total widen divide nonwriting unclear'.split())
  for label,rules in [('all',lambda r:True),('control',control),('both cut',lambda r:flags(r)=='FF'),('first cut second usable',lambda r:flags(r)=='FK'),('one cut',lambda r:flags(r).count('F')==1),('combined',lambda r:'J'in flags(r)),('art',lambda r:'I'in flags(r)),('unknown',lambda r:'?'in flags(r))]+[(key,lambda r,k=key:r['reader']==k)for key in sorted({r['reader']for r in rows})]:
   v=[label,*measures([r for r in rows if rules(r)])]
   wr.writerow(v);print(*v)
 check=[(r['vote'],r['again'])for r in rows if r['again']]
 for m in (more,divided,lambda s:s=='N',lambda s:s=='?'):
  print(Counter((m(a),m(b))for a,b in check))
 print('edge sets equal',sum(set(a)&set('TBLR')==set(b)&set('TBLR')for a,b in check))
 print('distance',Counter(abs(int(a[-1])-int(b[-1]))for a,b in check if divided(a)and divided(b)))
 print('scans',len(set(r['scan']for r in rows)))
