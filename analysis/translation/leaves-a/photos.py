"""Reproduce the two wider checks and optionally the working sheets."""
import sys
sys.dont_write_bytecode=True
from yale import *
for n in [197,224]:
    p,x,y,w,h=full(n)
    subprocess.run(['vips','crop',str(p),str(D/f'F{n}-wide.jpg')+'[Q=97]',*map(str,(x-150,y-160,w+300,h+250))],check=True)
if '--sheets' in sys.argv:
    subprocess.run(['bash','view.sh'],cwd=D,check=True)
    for line in (D/'decisions.txt').read_text().splitlines():inspect(int(line.split()[0]))
    for script in ('detail.sh','pairs.sh'):subprocess.run(['bash',script],cwd=D,check=True)
