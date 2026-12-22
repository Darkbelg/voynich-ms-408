"""Verbatim source details, upright where needed. Keep the larger original source and context links."""
from prepare import *
import json
folder=here/'details';folder.mkdir(exist_ok=True)
def tile(r):
 n=r['scan'];src=sources[n];p=base/src['file'];w=580;h=242
 l,t,a,b=map(int,r['box'].split())
 dest=folder/(r['ink']+'.jpg')
 x=max(w//2,min((l+a)//2,int(src['width'])-w//2))
 y=max(h//2,min((t+b)//2,int(src['height'])-h//2))
 z=int(r['angle'])
 if z:x,y=(l+a)//2,(t+b)//2
 if not dest.exists() or z:
  if z==0:v('crop',p,str(dest)+'[Q=94]',x-w//2,y-h//2,w,h)
  else:
   with tempfile.TemporaryDirectory() as tmp:
    q=Path(tmp)/'raw.v';s=Path(tmp)/'turned.v'
    x1=max(0,x-345);y1=max(0,y-345)
    x2=min(int(src['width']),x+345);y2=min(int(src['height']),y+345)
    cut=Path(tmp)/'cut.v'
    v('crop',p,cut,x1,y1,x2-x1,y2-y1)
    v('embed',cut,q,x1-x+345,y1-y+345,690,690,'--extend','white')
    v('rotate',q,s,(-z)%360)
    v('smartcrop',s,str(dest)+'[Q=94]',w,h,'--interesting','centre')
 return dict(ink=r['ink'],cx=x,cy=y,w=w,h=h,turn_ccw=z,photo='details/'+dest.name,checksum=digest(dest))
def main():
 data=read('sites.tsv');local={r['order']:r for r in read('sources.tsv')+read('additional-sources.tsv')}
 save('register.tsv',[local[n] for n in sorted(local,key=int)])
 with ThreadPoolExecutor(max_workers=8) as pool:records=list(pool.map(tile,data))
 save('gallery.tsv',records)
 keys='scan panel segment ink sample run box signs at prefix suffix next left right a b firm exact plate batch tile'.split()
 rows=[{k:r[k] for k in keys} for r in data]
 for r in rows:
  source=local[r['scan']]
  r.update(photo='details/'+r['ink']+'.jpg',file=source['file'],yale=source['yale_original_url'],platefile=f"plates/{r['batch']}-{int(r['plate']):02}.png")
 pairlist=read('pairs.tsv')
 (here/'gallery.js').write_text('const entries='+json.dumps(rows,ensure_ascii=False)+';\nconst pairs='+json.dumps(pairlist,ensure_ascii=False)+';\n')
 print(len(records),'photographs')
if __name__=='__main__':main()
