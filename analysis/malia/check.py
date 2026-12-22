"""Count transitions directly in the public site's encoded lines, using the Python engine's length filter. No manuscript reading is assumed."""
from collections import Counter
import json
from pathlib import Path
src=Path(__file__).parent/'originals/web/data/voynich-data.js'
data=json.loads(src.read_text().split(' = ',1)[1].strip().rstrip(';'))
counts=Counter()
examples={}
for page in data['pages']:
    for line in page['lines']:
        t=line['t']
        if len(t)<3:
            continue
        for k,ab in enumerate(zip(t,t[1:])):
            counts[ab]+=1
            examples.setdefault(ab,(page['id'],line['n'],k))
print('Site lines of at least three positions, total transitions:',sum(counts.values()))
for a,b in data['stats']['forbidden']:
    print(data['names'][a], data['names'][b], counts[a,b],examples.get((a,b),''))
print('Different forbidden pairs observed:',sum(counts[a,b]>0 for a,b in data['stats']['forbidden']))
print('Locations use page, line n, zero-based position in t.')
