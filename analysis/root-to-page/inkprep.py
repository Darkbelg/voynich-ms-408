from merge import *
scans={r['order']:r for r in read('../../index.csv')}
ink={r['id']:r for r in read(base/'index.csv')}
log=[]
def cut(code,s,box):
 im=Image.open('../../'+scans[s]['file']);a=im.crop(box);a.save('ink/'+code+'.png')
 log.append(dict(code=code,scan=s,box=','.join(map(str,box))))
for j,x in enumerate('80 212 94 73 213'.split()):
 a,b,c,d=map(int,ink[x]['box'].split(','));cut('L'+str(j+1),nodes[x]['scan'],(a-40,b-40,c+40,d+40))
for j,y in enumerate('f17v f23r f45r f96v f43r f51r f18v f14r'.split()):
 r=data[codes[y]];cut('P'+str(j+1),r['scan'],(130,100,int(r['width'])-120,1070))
save('ink-boxes.csv',log)
