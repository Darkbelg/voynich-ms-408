"""Small local details from the ordinary colour scans, extracted with libvips."""
from study import *
import subprocess
photos={int(s['order']):s for s in rows(A.parent/'index.csv',',')}
def extract(dest,n,box):
    f=photos[int(n)]['file']
    subprocess.run(['vips','crop',A.parent/f,dest,*map(str,box)],check=True)
if __name__=='__main__':
    (HERE/'examples').mkdir(exist_ok=True)
    for name,n,rect in [('f108r',193,(1310,1260,645,390)),('f66r',119,(1130,2270,617,355)),('f83r',151,(1410,1500,625,340)),('reverse',142,(2010,720,620,340)),('both',145,(398,406,1740,385)),('together',141,(695,313,600,370)),('opening',185,(725,95,555,340)),('inside',185,(430,780,560,385)),
       ('variant',185,(1250,1130,600,350)),('upper',199,(900,190,490,373)),('lower',199,(860,915,500,384)),
       ('rare1',192,(1920,200,439,352)),('rare2',199,(1450,1960,474,365)),('exception1',39,(977,760,450,400)),
       ('exception2',91,(1800,950,417,351)),('exception3',158,(7400,435,450,307))]:
        extract(HERE/f'examples/{name}.png',n,rect)
