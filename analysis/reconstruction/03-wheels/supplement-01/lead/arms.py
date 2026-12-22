from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from prepare import *
from PIL import Image
for s,x,y,u,v in [(124,990,870,2420,2240),(124,1100,1960,2830,2870),(128,774,920,2330,1760),(131,3140,1270,4000,2420)]:
    with Image.open(work.parent/reg[s]['local']) as im:
        im.crop((x,y,u,v)).save(work/f'lead/{s}-{x}-{y}.png')
