"""Generate reader strips from ordinary Yale scans, leaving out the inscribed fields."""
import csv, subprocess, os
from pathlib import Path
os.chdir(Path(__file__).parent)
def run(*a):subprocess.run(list(map(str,a)),check=True)
p=Path('/tmp/voy-id')
p.mkdir(exist_ok=True)
panels=[(175,530,2695,'99r'),(176,690,2790,'99v'),(180,3100,5210,'102r1'),(180,5510,8160,'102r2'),(181,590,2960,'102v2')]
def rect(n,x1,x2,code):
 f=next(Path('../../../images').glob(str(n)+'_*.tif'))
 h=int(subprocess.check_output(['vipsheader','-f','height',f]))
 run('vips','crop',f,p/(code+'.png'),x1,0,x2-x1,h)
 run('vipsthumbnail',p/(code+'.png'),'-s','1230x1570','-o',p/(code+'-view.jpg[Q=91]'))
for a in panels:rect(*a)
