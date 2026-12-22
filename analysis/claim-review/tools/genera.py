"""Genus sets for every catalogue entry, using the index's own matching rules. Adds no new names."""
import csv, sys
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'analysis/herbal-index'))
from match import latin, fold, parts
SYN = {'Nymphaia': 'Nymphaea', 'Paenia': 'Paeonia', 'Tamus': 'Dioscorea', 'Cirsium': 'Carduus', 'Silybum': 'Carduus',
       'Dactylorhiza': 'Orchis', 'Ranunculus ficaria': 'Ficaria', 'Lychnis': 'Silene', 'Persicaria': 'Persicaria'}

def load():
    H = ROOT / 'analysis/herbal-index'
    plants = list(csv.DictReader(open(H / 'plants.tsv'), delimiter='\t'))
    bridge = defaultdict(set)
    for k in csv.DictReader(open(H / 'names/keys.tsv'), delimiter='\t'):
        for g, e in latin(k['taxon']): bridge[fold(k['label'])].add(g)
    known = {g for p in plants for g, e in latin(p['taxon'])} | {g for s in bridge.values() for g in s}
    for p in plants:
        s = {g for g, e in latin(p['taxon'])}
        if not s:
            for col in ('common', 'label'):
                for t in parts(p[col]):
                    w = fold(t)
                    if w.capitalize() in known: s.add(w.capitalize())
                    s |= bridge.get(w, set()) | bridge.get(w.removeprefix('de '), set())
        p['genera'] = {SYN.get(g, g) for g in s}
    return plants

if __name__ == '__main__':
    P = load(); by = defaultdict(list)
    for p in P: by[p['book']].append(p)
    for b, v in sorted(by.items(), key=lambda x: -len(x[1])):
        n = sum(bool(p['genera']) for p in v)
        if len(v) > 20: print(f"{b:12}{len(v):5}{n:5} mapped  {sum(len(p['genera'])>1 for p in v)} ambiguous")
