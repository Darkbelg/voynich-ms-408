"""Sensitivity after spotting single-point contacts. Same pairs and rankings."""
from copying import *
import csv
def main(archive):
 z=ZipFile(archive);out=[];events=[]
 sel=[r for r in csv.DictReader(open('copy_pairs.csv')) if r['width']=='5']
 for r in sel:
  if r['closest']!='1' and not r['other'].endswith('_02'):continue
  counts=[]
  for key in ['first','other']:
   n=r[key];prefix='strokes_evaluation/'+r['alphabet']+'/'+r['target']+'/'
   paths=read(z,prefix+n+'.txt')
   widths=[int(np.ptp(p,axis=0).max()) for p in paths]
   counts.append([len(paths),sum(len(p)>1 for p in paths),sum(q>=4 for q in widths)])
   if n in ['0983_01','0983_12','1252_01','1252_17','1271_01','1271_06','1246_01','1246_06'] and r['closest']=='1':
    for k,p in enumerate(paths):events.append(dict(name=n,order=k+1,points=len(p),extent=widths[k],start=' '.join(map(str,p[0])),end=' '.join(map(str,p[-1]))))
  out.append({**r,**{key:int(a!=b) for key,a,b in zip(['all_paths','without_one_point','extent_at_least_4'],*counts)}})
 for typ in ['second','nearest']:
  t=[r for r in out if (r['other'].endswith('_02') if typ=='second' else r['closest']=='1')]
  print(typ,len(t),[sum(r[k] for r in t) for k in ['all_paths','without_one_point','extent_at_least_4']])
 write('copy_sensitivity',out);write('copy_examples',events)
if __name__=='__main__':main(sys.argv[1])
