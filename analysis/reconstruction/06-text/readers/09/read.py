from PIL import Image
import csv,sys
root='../../../../../'
idx={int(r['order']):r for r in csv.DictReader(open(root+'index.csv')) if 201<=int(r['order'])<=213}
pan=[r for r in csv.DictReader(open(root+'inventory/panels.csv')) if int(r['scan']) in idx]
n=int(sys.argv[1])
p=next(r for r in pan if int(r['scan'])==n)
assert p['file']==idx[n]['file']
im=Image.open(root+p['file'])
w,h=im.size
def note(s):print(s,file=open('notes.md','a'))
if len(sys.argv)==2:
 c=im.copy();c.thumbnail((800,480));c.save(f'{n}.jpg',quality=92)
 note(f'\n## {n}\n\n{n}.jpg (0,0,{w},{h})')
for i,b in enumerate(sys.argv[2:]):
 box=tuple(map(int,b.split(',')))
 path=f'{n}-{box[0]}-{box[1]}.png'
 im.crop(box).save(path)
 note(f'\n{path} {box}')
