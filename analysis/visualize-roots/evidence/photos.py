"""Direct crops from the original ordinary colour images. No sharpening or colour change."""
from compare import *
import subprocess
photos=[]
Path('ink').mkdir(exist_ok=True)
def crop(key,ws,padx=54,pady=26):
    n=ws[0].n
    s=sources[n]
    orig='../'+s['file']
    x=max(0,min(box(w)[0] for w in ws)-padx)
    y=max(0,min(box(w)[1] for w in ws)-pady)
    right=min(int(s['width']),max(box(w)[2] for w in ws)+padx)
    bottom=min(int(s['height']),max(box(w)[3] for w in ws)+pady)
    f='ink/'+str(key)+'.png'
    args=['vips','crop',orig,f,str(x),str(y),str(right-x),str(bottom-y)]
    subprocess.run(args,check=True)
    photos.append(dict(crop=f,scan=n,ink=' '.join(m[2] for w in ws for m in w.items),runs=ids(ws),origin=orig,yale=s['yale_original_url'],x=x,y=y,right=right,bottom=bottom))
for i,ws in captions.items():
    if ws:crop('d'+str(i),ws)
for n,rr in {'herb':[3600902,3600903],'band':[18003404,18003405],'earlier':[17501603],'discs':[16402802],'discs2':[18000204],'repeat':[17500408,17512101],'right':[18210201],'left':[18210101],'trace':[17801310],'trace2':[10800703],'cross':[17500803],'cross2':[10101103], 'neighbours':[17511901,17512001]}.items():
    crop(n,[runs[r] for r in rr],90,40)
for r in [10701303,10701504,10702208,10701604,2200107,4800206,4800403,7301103,16700207,17500606,10100805,18003701]:
    crop(str(r),[runs[r]],84,40)
for r in [18003608,3600704,4200307,18002102,7402302,401804,83,4200204,6300501,18304607,19404006,20303804]:
    crop(str(r),[runs[r],runs[r+1]],75,38)
for rec in read('echoes.tsv'):
    crop('control'+rec['id'],[runs[int(rec['one'])],runs[int(rec['two'])]],65,30)
save('crops.tsv',photos)

