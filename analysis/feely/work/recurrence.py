#!/usr/bin/env python3
"""Check where the f78r label sign sequences occur elsewhere in the reviewed dictionary.

Also decodes Feely's L2 sequence with the strict chart key (giving FEMMIR, not
FEMMIN) and records the 46 occurrences of the exact five-sign sequence.
Outputs: recurrence_labels.tsv, recurrence_L2_occurrences.tsv
"""
import csv, os, collections

ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual/symbols/words.tsv'
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    rows = list(csv.DictReader(open(VIS), delimiter='\t'))
    byseg = collections.defaultdict(list)
    for r in rows:
        byseg[(r['scan'], r['segment'])].append(r)
    labels = list(csv.DictReader(open(os.path.join(HERE, 'labels.tsv')), delimiter='\t'))
    out = []
    for lab in labels:
        sig = lab['symbols']
        hits = [r for r in rows if r['symbols'] == sig]
        standalone = [r for r in hits if len(byseg[(r['scan'], r['segment'])]) == 1]
        out.append(dict(label_id=lab['label_id'], dict_word=lab['dict_word'],
                        symbols=sig, feely_latin=lab['feely_latin'].split(' = ')[0],
                        occurrences=len(hits),
                        folios=len({r['folio'] for r in hits}),
                        standalone=len(standalone),
                        in_running_lines=len(hits) - len(standalone)))
    with open(os.path.join(HERE, 'recurrence_labels.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t')
        w.writeheader(); w.writerows(out)
    for r in out:
        print(f"{r['label_id']} {r['feely_latin']:15} {r['symbols']:18} occurs {r['occurrences']:2d}x "
              f"on {r['folios']:2d} folios ({r['standalone']} standalone, {r['in_running_lines']} in lines)")

    l2 = next(r for r in labels if r['label_id'] == 'L2')
    hits = [r for r in rows if r['symbols'] == l2['symbols']]
    detail = []
    for r in hits:
        seg = sorted(byseg[(r['scan'], r['segment'])], key=lambda x: int(x['box'].split()[0]))
        detail.append(dict(word=r['word'], scan=r['scan'], folio=r['folio'],
                           segment=r['segment'], segment_len=len(seg),
                           symbols=r['symbols'],
                           context=' '.join(x['symbols'] for x in seg)))
    with open(os.path.join(HERE, 'recurrence_L2_occurrences.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(detail[0]), delimiter='\t')
        w.writeheader(); w.writerows(detail)

if __name__ == '__main__':
    main()
