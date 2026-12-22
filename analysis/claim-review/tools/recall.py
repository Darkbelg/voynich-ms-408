"""Did a reader think of this plant while describing? Matched on the first five letters of the plant's names in the deck."""
import csv, re
import numpy as np
from pathlib import Path
A = Path(__file__).resolve().parents[1]; SKIP = {'herb', 'minor', 'major', 'genus', 'plant', 'wild', 'group', 'common', 'black', 'white', 'spotted', 'sweet'}; WORDS = {}
for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t'):
    WORDS.setdefault(r['name'], set()).update(w[:5] for w in re.findall(r'[a-z]{4,}', ' '.join((r['name'], r['common'], r['taxon'], r['label'])).lower()) if w not in SKIP)
def recalled(desc, ids, names): return np.array([any(w in r['name'].lower() for r in desc[i] for w in WORDS.get(n, ())) for i, n in zip(ids, names)])
