"""Check AtLiTeG's index against its reading text without editing either."""
from pathlib import Path
import csv
import hashlib
import re
from collections import Counter

root = Path(__file__).parent
for row in csv.DictReader((root/'sources.tsv').open(), delimiter='\t'):
    if row['local_path']:
        data = (root/row['local_path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row['sha256']
index = (root/'originals/cuoco.html').read_text()
cards = re.findall(r'<div class="testo-ricetta">\s*(.*?)\s*</div>', index, re.S)
print('Index cards, distinct bodies, distribution', len(cards), len(set(cards)), Counter(Counter(cards).values()))
book = (root/'originals/cuoco-reading.html').read_text().splitlines()[266]
front, *recipes = book.split('<div class="ricetta">')
print('Reading blocks', len(recipes))
assert len(recipes) == 136 and 'CXXXVI' in recipes[-1]
print('Literal olio in blocks', [i for i, block in enumerate(recipes, 1)
      if re.search(r'\bolio\b', re.sub('<[^>]+>', ' ', block), re.I)])
