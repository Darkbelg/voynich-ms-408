from pathlib import Path
import csv, subprocess, hashlib, sys
P=Path(__file__).resolve().parent
D=P/'../../dictionary/10-review/visual/reader-guide'
sys.path.insert(0,str(D.resolve()))
from plates import sheet,vips
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(fn,rows):
 with open(P/fn,'w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(f):
 with open(f,'rb') as t:return hashlib.file_digest(t,'sha256').hexdigest()
raw=subprocess.check_output(['node',P/'../../grounding/display.cjs','203']).decode().splitlines()
ms=[x.split('\t') for x in raw]
sites=[dict(ink=s[2],left=s[7],top=s[8],right=s[9],bottom=s[10]) for s in ms if s[3] in ('G7','G4','G6')]
assert sites==read(P/'locations.tsv')
r={s['ink']:dict(scan=203,code=str(i+1),**s) for i,s in enumerate(sites)}
src=next(s for s in read(P/'../../grounding/sources.tsv') if s['order']=='203')
f=P/'..'/src['file'];assert sha(f)==src['sha256']
crops=[]
def crop(name,x,y,w,h):
 dest=P/(name+'.png');vips('crop',f,dest,x,y,w,h)
 crops.append(dict(name=name,x=x,y=y,w=w,h=h,sha256=sha(dest),source='../'+src['file'],yale=src['yale_original_url'],institution=src['institution'],retrieved=src['retrieved'],original_sha256=src['sha256']))
if __name__=='__main__':
 for i in range(0,len(sites),12):
  sheet(list(r.values())[i:i+12],P/f'heads-{i//12+1}.png',4,241,222,2.4)
 for ink,d in r.items():
  l,t,bx,by=[int(d[k]) for k in ('left','top','right','bottom')]
  crop(ink,l-193,t-150,bx-l+386,by-t+300)
 save('contexts.tsv',crops)
