#!/usr/bin/env python3
"""Check Feely's printed label readings against his own printed alphabet.

Inputs (in this folder):
  feely_chart.tsv  - transcription of D'Imperio (1978) Fig. 25 alphabet table
  labels.tsv       - the six f78r labels Feely used, with the dictionary's sign
                     sequence for the same ink and Feely's drawn glyph/letter rows
The per-glyph alignments below are read from the spacing in Fig. 25.
Output: label_check.tsv (one row per glyph in the six labels) and a summary.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))

# Value sets for each glyph class, as printed in the chart (parenthetical
# alternatives included).  'tail' and 'nine' are the same loop-with-tail family
# in D'Imperio's redrawing; they are kept apart here because the chart prints
# them as separate rows.
CHART = {
    'o':     {'F', 'B', 'V', 'O'},
    'Ḟ':     {'E'},
    'c':     {'C', 'M'},
    '8':     {'I', 'EX', 'ME'},
    'ɡ':     {'L', 'NE', 'TINC'},
    '9':     {'R', 'N(UNT)'},
    'a':     {'S'},
    '2':     {'A', 'T', 'ST', 'RUM', 'N(UNT)', 'UM'},
    'ḞḞ':    {'UND', 'UNDR', 'PERM', 'EM', 'ME', 'MER'},
}

# Per-glyph alignment of Feely's letter row to his drawn glyph row in Fig. 25.
LABELS = {
 'L1': [('o','F'),('Ḟ','E'),('c','M'),('c','M'),('8','I'),('ɡ','N'),('8','I'),('ɡ','N'),('o','O')],
 'L2': [('o','F'),('Ḟ','E'),('c','M'),('c','M'),('8','I'),('ɡ','N')],
 'L3': [('8','I'),('a','S'),('2','T'),('a','S'),('ɡ','N'),('o','F'),('ḞḞ','UNDU'),('9','NTR')],
 'L4': [('8','I'),('c','M'),('c','M'),('c','C'),('8','I'),('a','S'),('ɡ','N'),('9','NTR')],
 'L5': [('o','F'),('Ḟ','E'),('a','S'),('2','T'),('o','O'),('8','I'),('ɡ','N'),('2','ST'),
        ('ɡ','N'),('o','U'),('2','T'),('o','U'),('2','T'),('9','NTR')],
 'L6': [('o','F'),('Ḟ','E'),('a','S'),('2','T'),('a','S'),('ɡ','N')],
}

def main():
    out = []
    for lab, pairs in LABELS.items():
        for i, (g, v) in enumerate(pairs, 1):
            allowed = CHART[g]
            ok = v in allowed
            # 'N(UNT)' and 'UM' are compounds with a preceding 2; note them separately
            out.append(dict(label=lab, position=i, glyph=g, feely_value=v,
                            in_chart='yes' if ok else 'no',
                            chart_values_for_glyph=' | '.join(sorted(allowed))))
    with open(os.path.join(HERE, 'label_check.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t')
        w.writeheader(); w.writerows(out)
    tot = len(out); bad = sum(r['in_chart']=='no' for r in out)
    print(f'{tot} glyph positions in 6 labels; {bad} use a value not printed for that glyph ({bad/tot:.0%})')
    for lab, pairs in LABELS.items():
        vals = {}
        for g, v in pairs: vals.setdefault(g, []).append(v)
        multi = {g: sorted(set(v)) for g, v in vals.items() if len(set(v)) > 1}
        print(f'  {lab}: {len(pairs)} glyphs; one glyph carrying several values in one word: {multi or "-"}')
    print('per-label mismatches:')
    for lab in LABELS:
        rs = [r for r in out if r['label'] == lab]
        print(f"  {lab}: {sum(r['in_chart']=='no' for r in rs)}/{len(rs)}", 
              '; '.join(f"{r['glyph']}={r['feely_value']}" for r in rs if r['in_chart']=='no'))

if __name__ == '__main__':
    main()
