"""Does the method still work on pictures whose plant no reader thought of? Synonyms are matched through the deck's own names and a short list."""
import csv, re
import numpy as np
from blindid import A, Deck, load, reader_agreement
from fit import crossfit
desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); S, Pm, ki, B = crossfit(D, D.tensor(), reader_agreement(desc)); rows = {r['id']: r for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}
words = {}
for r in rows.values(): words.setdefault(r['name'], set()).update(w[:5] for w in re.findall(r'[a-z]{4,}', ' '.join((r['name'], r['common'], r['taxon'], r['label'])).lower()) if w not in ('herb', 'minor', 'major', 'genus', 'plant', 'wild'))
said = np.array([any(w in r['name'].lower() for r in desc[i] for w in words[rows[i]['name']]) for i in D.ids]); any_ = np.array([any(r['name'].strip('- ') for r in desc[i]) for i in D.ids])
ok = ~np.isnan(S[np.arange(len(ki)), ki]); rank = np.array([1 + np.nansum(S[i] > S[i, ki[i]]) for i in range(len(ki))])
for t, m in (('a reader thought of the right plant', said), ('a reader thought of something, never the right plant', any_ & ~said), ('nothing came to mind', ~any_)):
    q = m & ok; print(f'{t}: {q.sum()} pictures, right name first {np.mean(rank[q]==1):.2f}, first 10 {np.mean(rank[q]<=10):.2f}, lower half {np.mean(rank[q]>68):.2f}')
