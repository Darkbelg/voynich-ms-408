from PIL import Image
from pathlib import Path
for name,box in [('036',(1720,765,2710,1150)),('086',(1440,920,2720,1340)),('180',(5470,2100,7620,3050))]:
    scan=Image.open(next(Path('../../../images').glob(name+'_*')))
    scan.crop(box).save(name+'.png')
