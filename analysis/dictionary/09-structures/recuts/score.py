from panels import *
import re
from PIL import ImageChops,ImageFilter

def responses(pattern,sheets):
 votes={}
 for f in sorted((T/'votes').glob(pattern+'.txt')):
  for line in f.read_text().splitlines():
   j,*codes=line.split();j=int(j)
   assert j not in votes and len(codes)==18 and all(re.fullmatch(r'[?N]|(?:K|[TBLR]+)[1-9]?',c) and len(set(c))==len(c) for c in codes),line
   votes[j]=(f.stem,codes)
 assert set(votes)==set(sheets),set(sheets)^votes.keys()
 return votes
def opening(patch,d):
 w=patch.width
 dark=np.asarray(ImageChops.subtract(patch.filter(ImageFilter.BoxBlur(12)),patch.filter(ImageFilter.BoxBlur(1)),offset=-8))
 cost=np.convolve(dark.sum(axis=0),np.ones(9),'same')
 m=w*int(d)/10
 x=min(range(max(1,int(np.ceil(m-.06*w))),min(w,int(m+.06*w)+1)),key=lambda i:(cost[i],abs(i-m),i))
 return x,int(cost[x])
def project(b,c,patch):
 w,h=size(b)
 l,t,r,d=-60*('L'in c),-40*('T'in c),w+60*('R'in c),h+40*('B'in c)
 result=dict(rect=[l,t,r,d],area=footprint(b,(l,t,r,d)))
 if c[-1].isdigit():
  x,cost=opening(patch,c[-1])
  trace=footprint(b,(x,t,x,d))
  result.update(cut=x,cost=cost,trace=[trace[0],trace[-1]])
  result['parts']=[footprint(b,(l,t,min(r,x+12),d)),footprint(b,(max(l,x-12),t,r,d))]
 return result
def generate():
 first=responses('r*',range(1,241))
 make_ink='--ink'in sys.argv
 second={} if make_ink else responses('v*',range(7,241,10))
 last=None
 rec=[]
 for i,r in enumerate(read(T/'key.csv',','),1):
  j,k=int(r['sheet']),int(r['item'])-1
  n,key=addr(r);b=boxes[n,key];w,h=size(b)
  code=first[j][1][k];other=second[j][1][k]if j in second else ''
  split=code[-1].isdigit() or other[-1:].isdigit()
  if make_ink or (split and 'zone'not in b):
   if last!=n:
    with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
    last=n
  if make_ink:
   scale=min(1.,475/w,108/h)
   img=tile(im,b,w,h,scale)
   img.save(T/f'ink/{i}.jpg',quality=95,subsampling=0)
   continue
  patch=None
  if split:
   if 'zone'in b:
    with Image.open(O/zones[b['zone']]['view'])as inp:patch=inp.crop(b['uv']).convert('L')
   else:
    l,t,x,y=b['b']
    patch=Image.fromarray(im[t:y,l:x]).rotate(-b.get('turn',0),expand=True).convert('L')
   assert patch.size==(w,h)
  rec.append(dict(id=i,**r,reader=first[j][0],vote=code,check=second[j][0]if other else '',again=other,proposal=save(project(b,code,patch)),alternative=save(project(b,other,patch))if other else '',inspect=f'../index.html#recut/{i}'))
 if make_ink:return
 with open(T/'observations.csv','w')as f:
  wr=csv.DictWriter(f,list(rec[0]));wr.writeheader();wr.writerows(rec)
if __name__=='__main__':generate()
