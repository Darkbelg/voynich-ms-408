from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
s=next(r for r in read('sources.csv') if r['order']=='112')
with Image.open(s['local']) as im:
    im.crop((2020,610,2240,735)).resize((880,500),Image.Resampling.NEAREST).save('lead/side.png')
