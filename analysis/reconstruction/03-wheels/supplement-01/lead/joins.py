from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from prepare import *
from PIL import Image
for s,x,y,u,v in [(115,480,200,2340,790),(130,5400,730,6730,2190),(115,430,810,2370,1550),(119,40,550,1270,1410),(126,6940,410,8500,1090)]:
    with Image.open(work.parent/reg[s]['local']) as im:
        im.crop((x,y,u,v)).save(work/f'lead/{s}-{x}-{y}.png')
