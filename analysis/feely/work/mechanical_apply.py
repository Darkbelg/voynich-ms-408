#!/usr/bin/env python3
"""Apply Feely's printed alphabet as a fixed substitution key to f78r and f79r.

Feely's values are taken from analysis/feely/work/feely_chart.tsv (transcribed
from D'Imperio 1978, Fig. 25, adapted from Feely 1943, pp. 11, 34-35).  The
strict key below uses the chart's plain single-letter value for each glyph that
occurs in Feely's six f78r readings, with two cups of G2 read as M M as he did
in FEMMIN.  Signs absent from his label readings are rendered '?'.

Inputs:
  analysis/dictionary/10-review/visual/symbols/words.tsv
  analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt
  labels.tsv (to mark the six f78r labels Feely used)
Outputs:
  decoded_pages.tsv, mechanical_stats.tsv
"""
import csv, os, re, collections

ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual/symbols/words.tsv'
LAT = ROOT + '/analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt'
HERE = os.path.dirname(os.path.abspath(__file__))

STRICT = {
    '▲': 'F',   # G87  o  (chart F(BVO)/O(FVB))
    '■': 'E',   # G3   Ḟ  (E)
    '◆': 'MM',  # G2   cc (C or M per cup; Feely read MM in FEMMIN)
    '●': 'C',   # G296 c  (C or M)
    '★': 'I',   # G64  8  (I/EX/ME)
    '□': 'L',   # G54  ɡ  (L/NE/TINC)
    '✚': 'R',   # G75  9  (R)
    '✦': 'S',   # G57  a  (S)
    '◈': 'T',   # G63  2  (A/T/ST/RUM/N/UM)
    '◤': 'UND', # G6   ḞḞ (UND/UNDR/PERM/EM/ME/MER)
}

def decode(symbols):
    """Strict fixed substitution. Bracketed partial signs become '?'."""
    out = []
    i = 0
    while i < len(symbols):
        ch = symbols[i]
        if ch == '[':
            while i < len(symbols) and symbols[i] != ']':
                i += 1
            out.append('?')
        elif ch == ']':
            pass
        elif ch in STRICT:
            out.append(STRICT[ch])
        elif ch == '.':
            pass
        else:
            out.append('?')
        i += 1
    return ''.join(out)

def load_labels():
    with open(os.path.join(HERE, 'labels.tsv')) as f:
        return {r['dict_word']: r for r in csv.DictReader(f, delimiter='\t')}

def load_page(scan, label_map):
    rows = [r for r in csv.DictReader(open(VIS), delimiter='\t')
            if r['scan'] == scan and int(r['segment']) < 900]
    for r in rows:
        r['decoded'] = decode(r['symbols'])
        r['kind'] = 'prose'
    byseg = collections.defaultdict(list)
    for r in rows:
        byseg[(r['scan'], r['segment'])].append(r)
    for r in rows:
        if r['word'] in label_map or len(byseg[(r['scan'], r['segment'])]) == 1:
            r['kind'] = 'label'   # includes standalone pool-edge note 14103001
    return rows

def lines(rows):
    byseg = collections.defaultdict(list)
    for r in rows:
        byseg[int(r['segment'])].append(r)
    for seg in sorted(byseg):
        yield seg, sorted(byseg[seg], key=lambda r: int(r['box'].split()[0]))

def main():
    label_map = load_labels()
    latin = set(re.findall('[a-z]+', open(LAT, encoding='utf-8', errors='ignore').read().lower()))
    out = []
    stats = []
    for scan, folio in (('141', 'f78r'), ('143', 'f79r')):
        rows = load_page(scan, label_map)
        for seg, ws in lines(rows):
            out.append(dict(folio=folio, scan=scan, segment=f'{seg:03d}',
                            word=ws[0]['word'], kind=ws[0]['kind'],
                            symbols=' '.join(w['symbols'] for w in ws),
                            decoded=' '.join(w['decoded'] for w in ws)))
        prose = [r for r in rows if r['kind'] == 'prose']
        dec = [r for r in prose if '?' not in r['decoded']]
        hits = [r for r in dec if r['decoded'].lower() in latin]
        stats.append(dict(folio=folio, scan=scan, rows=len(rows),
                          labels=sum(r['kind'] == 'label' for r in rows),
                          prose_tokens=len(prose),
                          tokens_without_unknown=len(dec),
                          latin_lexicon_hits=len(hits),
                          hit_pct_of_decodable=f'{100*len(hits)/len(dec):.1f}%' if dec else '0',
                          hit_examples=' '.join(sorted({r['decoded'] for r in hits}))[:120]))
    with open(os.path.join(HERE, 'decoded_pages.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t')
        w.writeheader(); w.writerows(out)
    with open(os.path.join(HERE, 'mechanical_stats.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(stats[0]), delimiter='\t')
        w.writeheader(); w.writerows(stats)

    for s in stats:
        print(f"{s['folio']}: {s['rows']} rows ({s['labels']} labels, {s['prose_tokens']} prose tokens); "
              f"{s['tokens_without_unknown']} prose tokens fully decodable; "
              f"{s['latin_lexicon_hits']} match the Latin word list ({s['hit_pct_of_decodable']}); "
              f"examples: {s['hit_examples']}")
    # show sample rendered lines
    for folio in ('f78r', 'f79r'):
        print(f'\n--- {folio} sample lines (strict chart key) ---')
        n = 0
        for o in out:
            if o['folio'] == folio and o['kind'] == 'prose':
                print(f"{o['segment']}: {o['decoded']}")
                n += 1
                if n >= 10:
                    break
    print('\n--- six f78r labels under strict chart key (dictionary sign groups) ---')
    for o in out:
        if o['folio'] == 'f78r' and o['kind'] == 'label':
            print(f"{o['word']}  {o['symbols']}  ->  {o['decoded']}")

if __name__ == '__main__':
    main()
