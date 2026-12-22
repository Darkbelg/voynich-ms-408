"""Append current comparisons to the historical table, keeping the original TSV intact."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def comparison():
    data = read('assignments.tsv')
    if len(data) != 86:
        raise ValueError('Expected 86 assignments')
    lines = ['', '## Colour comparison', '',
             '[Nine plants and the fresh reader decisions](../colour/README.md) · [Raw colours and scores](../colour/assignments.tsv)', '',
             'Ranks run from 1 to 138. A smaller number means a closer fit. The colour column adds flower hues recorded by both readers. A dash means no labelled picture. Where only rivals have a usable comparison, the proposed plant’s own score stays fixed.', '',
             '| Drawing | Working name | Flower hues used | Reference hues | Original rank | With colour |',
             '|---|---|---|---|---:|---:|']
    for r in sorted(data, key=lambda x: (int(x['id'][1:3]), x['drawing'])):
        key = r['drawing']
        link = f"[{r['folio']} · {key}](../packets/drawings/{key}.jpg)"
        plant = f"[{r['working_name']}](../register/index.html#{r['id']})"
        hue = r['agreed'] or r['comparison']
        ref = r['reference_hues'] or ('rivals only' if r['comparison'] == 'rivals only' else '—')
        old, new = r['original_rank'] or '—', r['with_colour'] or '—'
        if new != old:
            new = f'**{new}**'
        lines.append(f'| {link} | {plant} | {hue} | {ref} | {old} | {new} |')
    return '\n'.join(lines) + '\n'
