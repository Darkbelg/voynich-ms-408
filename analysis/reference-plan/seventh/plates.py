"""Crop unaltered Yale colour photographs, include neighbours and check the archive."""
import csv,subprocess,hashlib
from pathlib import Path
d=Path(__file__).resolve().parent
r=d.parents[2]
def read(p,sep='\t'):
    with open(p) as f:return list(csv.DictReader(f,delimiter=sep))
def save(name,rows):
    with open(d/name,'w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
s={int(x['order']):x for x in read(r/'analysis/dictionary/10-review/corpus/sources.csv',',')}
files=[s[i] for i in [3,130,135,138,140,145,147,152,153,195]]
for row in files:
    assert hashlib.sha256((r/row['file']).read_bytes()).hexdigest()==row['sha256']
    row['restored']='2026-12-24' if row['order']=='147' else ''
save('photos.tsv',files)
def crop(i,name,x,y,w,h):
    subprocess.run(['vips','crop',str(r/s[i]['file']),str(d/'ink'/(str(name)+'.png')),str(x),str(y),str(w),str(h)],check=True)
crop(3,'page',434,735,2040,1660)
loc={int(t['ink']):list(map(int,t['box'].split())) for t in read(r/'analysis/dictionary/10-review/visual/symbols/current/locations.tsv') if t['scan']=='3' and t['box']}
# x of underline is based on the row's low bodies, not projected boxes of overhead marks.
raw=[(5,212,215,2090,899),(6,219,222,806,1104),(8,291,292,1848,1283),(9,300,302,704,1542),(10,331,334,831,1631),(11,355,357,558,1730),(12,390,392,1089,1805),(13,411,412,553,1888),(14,453,455,1368,1962),(15,469,471,614,2028),(16,517,520,0,2127),(17,527,530,0,2203)]
rows=[]
for j,(line,i,k,t,base) in enumerate(raw):
    x,y,a,b=zip(*(loc[n] for n in range(i,k+1)))
    start=min(x);end=max(a)
    cx=(start+end)//2-122;cy=base-85
    if line==10:cy-=14
    if line==6:cy-=10
    crop(3,line,cx,cy,244,142)
    rows.append(dict(line=line,first=i,last=k,box=' '.join(map(str,[start,min(y),end,max(b)])),crop_x=cx,crop_y=cy,low_start=start-cx,preserved=t-cx if t else 0,low_end=end-cx,baseline=base-cy))
save('lines.tsv',rows)
crop(130,'gemini',5430,190,650,510)
for n,x,y in [(135,1880,1448),(153,693,2334)]:
    crop(n,n,x,y,400,183)
    crop(n,str(n)+'-full',x-300,y-321,1000,825)
crop(3,'second',1515,1420,244,165)
crop(3,'opening',480,1370,1925,240)
crop(3,'above',1780,1080,610,284)
for name,x,y,w,h in [('134r',1227,1515,122,60),('134v',1451,484,131,62)]:
    subprocess.run(['vips','crop',str(d/'german/originals/cpg147'/(name+'.jpg')),str(d/'ink'/(name+'.png')),str(x),str(y),str(w),str(h)],check=True)
crop(135,'135-2-full',275,274,855,422)
crop(135,'135-2',314,347,400,183)
for name,x,y,w,h in [('134r',1080,1495,360,120),('134v',1200,469,380,123)]:
    subprocess.run(['vips','crop',str(d/'german/originals/cpg147'/(name+'.jpg')),str(d/'german'/('front.png' if name=='134r' else 'back.png')),str(x),str(y),str(w),str(h)],check=True)
