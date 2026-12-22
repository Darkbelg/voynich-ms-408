"""Reproduce the ordinary-colour working crops. Originals are unchanged."""
from pathlib import Path
import csv, subprocess, hashlib
here = Path(__file__).resolve().parent
root = here.parents[2]
with (root/'index.csv').open() as f:
    photos={int(row['order']):row for row in csv.DictReader(f)}
windows = [(31,'hemp',330,230,1360,785,1),
           (50,'plantain',1130,185,2250,780,1),
           (160,'shared',0,0,2893,3697,3),
           (160,'shared-line',690,690,1580,1210,1),
           (160,'right-line',1810,2020,2840,2670,1),
           (162,'leaf',5860,130,9050,2850,3),
           (162,'label',7830,365,8630,1000,1),
           (162,'line',6070,2090,7570,2675,1),
           (123,'wheel',330,500,2660,2980,2),
           (123,'wheel-mark',810,1410,1850,2010,1),
           (199,'late-a',630,1870,1930,2480,1),
           (202,'late-b',450,1435,1430,2000,1),
           (202,'late-c',610,1910,2170,2370,1)]
def run():
    checked=set()
    with (here/'photographs.tsv').open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['scan','crop','box','reduction','original','url','sha256'])
        for scan,name,x1,y1,x2,y2,factor in windows:
            data=photos[scan]
            im=root/data['file']
            if scan not in checked:
                assert hashlib.sha256(im.read_bytes()).hexdigest()==data['sha256']
                checked.add(scan)
            out.writerow([scan,name+'.png',f'{x1} {y1} {x2} {y2}',factor,data['file'],data['yale_original_url'],data['sha256']])
            dest=here/(name+'.png')
            temp = here/(name+'.v') if factor>1 else dest
            subprocess.run(['vips','crop',im,temp,*map(str,(x1,y1,x2-x1,y2-y1))],check=True)
            if factor>1:
                subprocess.run(['vips','resize',temp,dest,str(1/factor)],check=True)
                temp.unlink()
if __name__=='__main__': run()
