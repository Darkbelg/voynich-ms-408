from PIL import Image
from pathlib import Path
import csv
rows=list(csv.DictReader(open('../../index.csv')))
c=[(127,1940,1710),(128,1500,1820),(129,1300,1740),(130,1250,1510),(130,3200,1510),(130,5100,1510),(130,7000,1510),(131,1850,1800),(131,4680,1800),(132,1400,1750),(133,1290,1870),(134,1650,1800)]
dst=Image.new("RGB",(4*340,3*235))
for i,(k,x,y) in enumerate(c):
 with Image.open('../../'+rows[k-1]['file']) as im:
    tile=im.crop((x-340,y-235,x+340,y+235))
    tile.save(f'inspect/c{i}.png')
    dst.paste(tile.resize((340,235)),(340*(i%4),235*(i//4)))
dst.save("inspect/check.jpg",quality=95)
