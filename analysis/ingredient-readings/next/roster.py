"""Reconcile the published P7 studies. No new shape, word or meaning is assigned here."""
import argparse
from collections import Counter
import csv
from io import StringIO
from pathlib import Path

here = Path(__file__).resolve().parent
study = here.parents[1] / 'rescan/distinct'
names = study / 'names'
context = names / 'context'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')


# Use the conservative exclusions of ingredient-readings/common.py. These are
# groups to withhold together, not a reconstruction of every original gathering.
def block(scan):
    for lo, hi, group in [(123, 124, '67-68'), (125, 128, '69-70'),
                          (129, 134, '71-74'), (155, 158, '85-86'),
                          (159, 166, '87-90'), (175, 182, '99-102')]:
        if lo <= scan <= hi:
            return group
    return {66: '33+40', 78: '34+39', 80: '33+40', 88: '44+45',
            113: '57+66', 115: '58+65', 144: '79+80', 146: '79+80',
            149: '77+82', 189: '106+113', 191: '107+112', 200: '106+113'}[scan]


def generate():
    fixed = {r['drawing']: r for r in read(study / 'trace/captions.tsv') if r['anchor_run']}
    sites = {(r['target'], r['side']): r for r in read(context / 'sites.tsv')}
    edges = {r['run']: r for r in read(context / 'edges.tsv') if r['name']}
    inputs = [r for r in read(names / 'windows.tsv') if r['extent'] == 'whole']
    assert len(inputs) == len(edges) == 27 and len(sites) == 44
    assert {r['runs'] for r in inputs} == set(edges)
    out = StringIO()
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow('candidate use assigned_panel folio scan withhold_together panel line row_slot segment_slot run ink box_px before after caption_details plant_details left left_firm right right_firm exposure'.split())
    totals = Counter()
    for r in sorted(inputs, key=lambda x: (x['name'], int(x['runs']))):
        key = r['runs']
        edge = edges[key]
        name = r['name']
        src = fixed[name]
        assert name == edge['name'] and src['predicted_panel'] == r['assigned_panel']
        use = 'caption' if key == src['run'] else 'plant' if key == src['anchor_run'] else 'other'
        totals[use] += 1
        sides = []
        for side in ['left', 'right']:
            if use == 'caption':
                assert (key, side) not in sites
                sides.extend(['source', ''])
            else:
                neighbour = sites[key, side]
                assert neighbour['name'] == name and neighbour['target_ink'] == r['ink']
                sides.extend([neighbour['eligibility'], neighbour['both_firm']])
                if neighbour['eligibility'] == 'eligible':
                    totals[side] += 1
        writer.writerow([name, use, r['assigned_panel'], r['folio'], r['scan'], block(int(r['scan'])),
                         r['panel'], r['line'], edge['row_slot'], edge['segment_slot'], key, r['ink'],
                         r['box'], r['before'], r['after'], r['caption_details'], r['plant_details'],
                         *sides, 'previously examined'])
    assert totals == Counter(caption=5, plant=5, other=17, left=12, right=9), totals
    return out.getvalue()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    file = here / 'sites.tsv'
    data = generate()
    if args.check:
        if data != file.read_text():
            raise SystemExit('P7 register differs. Check the source tables before regenerating.')
    else:
        file.write_text(data)
    print('27 previously examined locations, 12 usable left neighbours and 9 right')
