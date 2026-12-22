"""Description-only selection of low bowls described with a top opening."""
import csv, re
from pathlib import Path
here = Path(__file__).resolve().parent
held = here.parents[2] / 'dictionary/10-review/visual/symbols/current/held.tsv'
def target(note):
    # Only the first two sentences, ignoring group references and location numbers.
    s = '. '.join(note.lower().split('. ')[:2])
    s = re.sub(r'\b(?:g)?\d+[a-z]*\b', '', s)
    return (re.search(r'\blow (?:rounded |angular |open-topped )?bowl\b',s)
            and re.search(r'\b(?:opens?|gap|notch)\b',s)
            and re.search(r'\b(?:top|topped|upper|above|upwards?|crown)\b',s))
if __name__ == '__main__':
    with held.open() as f, (here / 'selection.tsv').open('w') as out:
        w = csv.DictWriter(out, ['ink','scan','folio','box','file','yale'],delimiter='\t',extrasaction='ignore',lineterminator='\n')
        w.writeheader()
        for row in csv.DictReader(f, delimiter='\t'):
            if target(row['note']):
                w.writerow(row)
