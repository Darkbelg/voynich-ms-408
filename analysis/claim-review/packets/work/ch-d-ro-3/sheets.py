import sys;sys.path.insert(0,'tools')
from look import *
def sheet(ims,out,h=1350):
    ims=[i.convert('RGB').resize((round(i.width*h/i.height),h),3) for i in ims]
    s=Image.new('RGB',(sum(i.width for i in ims)+10*len(ims),h),'white');x=0
    for i in ims: s.paste(i,(x,0)); x+=i.width+10
    s.save(WORK/('ch-d-ro-3/'+out),quality=85); print(out,s.size)
for n in range(135,154,2): sheet([Image.open(scan_file(n)),Image.open(scan_file(n+1))],f'p{n}.jpg')
B=ROOT/'analysis/medieval-reference/cases/baths/originals'
sheet([Image.open(B/f'f{k}r.jpg') for k in (14,15,16)],'val1.jpg',900)
sheet([Image.open(B/f'f{k}r.jpg') for k in (19,25)],'val2.jpg',900)
