from PIL import Image,ImageDraw
from pathlib import Path
import sys,csv
out=Path(__file__).parent
for n in sys.argv[1:]:
 im=Image.open(next(Path('images').glob(n+'_*.tif')))
 im.thumbnail((1650,740))
 im.save(out/(n+'.jpg'),quality=92)
