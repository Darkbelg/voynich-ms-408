from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from prepare import *
from PIL import Image
windows=[
(113,225,250,2430,1080),
(129,0,950,840,2270),
(114,445,290,1450,1270),
(127,820,245,1910,930),
(123,320,400,2260,1230),
(118,690,2090,2710,2980)]
for scan,x,y,u,v in windows:
    assert scan in eligible
    with Image.open(work.parent/reg[scan]['local']) as im:
        im.crop((x,y,u,v)).save(work/f'lead/{scan}-{x}-{y}.png')
