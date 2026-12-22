from prepare import *
files={d['order']:d for d in read('sources.csv')}
Path('detail').mkdir(exist_ok=True)
rr=[]
for l in Path('regions.txt').read_text().splitlines():
 n,key,*box=l.split();p='detail/'+n+'-'+key+'.png'
 with Image.open(files[n]['local']) as im:im.crop(tuple(map(int,box))).save(p,compress_level=2)
 rr.append(dict(scan=n,region=key,x0=box[0],y0=box[1],x1=box[2],y1=box[3],file=p))
write('regions.csv',rr)
