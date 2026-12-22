from pathlib import Path
from PIL import Image
T=Path(__file__).resolve().parent
for n,b in [(30,(510,669,1920,1069)),(144,(879,345,2600,726)),(187,(160,772,2350,1180)),(202,(380,239,2310,623))]:
 with Image.open(next((T.parents[4]/'images').glob('%03d_'%n+'*.tif')))as im:
  im.crop(b).save(T/f'{n}.png')
