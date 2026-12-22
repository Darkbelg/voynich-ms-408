from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
checks={117:(265,2250,1100,2780),108:(1160,275,2460,860),106:(810,440,1650,880),126:(3160,375,4830,945),132:(1820,1280,2600,2050)}
checks.update({122:(3150,2370,4240,3010),1320:(1200,330,2280,1020),1300:(2320,1040,3250,1830)})
for s,box in checks.items():
    with Image.open(root/index[s if s<1000 else s//10]['file']) as im:
        im.crop(box).save(here/f'lead/{s}-check.png')
