from build import *
src=next(d for d in read('key.tsv') if d['ink']=='140019028')
orig=root/src['source'];assert sha(orig)==src['original_sha256']
files=[]
for name,x,y,w,h,scale in [('adjacent.png',1938,1855,486,154,2),('context.png',1640,1660,1050,540,1)]:
 with TemporaryDirectory() as tmp:
  v('crop',orig,tmp+'/src.png',x,y,w,h)
  v('resize',tmp+'/src.png',root/name,scale,'--kernel','nearest')
  files.append(dict(file=name,x=x,y=y,w=w,h=h,scale=scale,sha256=sha(root/name),**{k:src[k] for k in ('source','original_sha256','retrieved','institution','yale')}))
save('adjacent.tsv',files)
