#!/usr/bin/env python3
"""Compare Feely's values for the signs on f78r with how those signs stand in
the book's word candidates and with Latin.

Book side: analysis/cappelli/work/positions.tsv (set 'all', 34,453 comparable
runs, 139,929 sign occurrences; produced by analysis/cappelli/work/positions.py
from analysis/dictionary/10-review/visual/symbols/words.tsv).
Latin side: analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt
(53,336 words, 333,150 letters; later classical Latin, a rough baseline).
Writes positions_compare.tsv and expansion_frequency.tsv.
"""
import csv, os, re, collections

ROOT = '.'
POS = ROOT + '/analysis/cappelli/work/positions.tsv'
LAT = ROOT + '/analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt'
HERE = os.path.dirname(os.path.abspath(__file__))

# Sign groups whose ink was matched on f78r's own labels (see labels.tsv).
# feely_chart: value(s) his printed table gives the drawn glyph.
# feely_label: value he used in the f78r labels (labels.tsv / check_labels.py).
ROWS = [
 ('G87', 'o',  'F (B V O); O (F V B)', 'F / O', 'f,b,v,o'),
 ('G64', '8',  'I; EX; ME',            'I',     'i'),
 ('G57', 'a',  'S',                     'S / ST', 's'),
 ('G63', '2',  'A; T; ST; RUM',         'T',     't'),
 ('G3',  'Ḟ',  'E',                     'E', 'e'),
 ('G2',  'cc', 'C or M (per cup)',      'M, M',  'm'),
 ('G296','c',  'C; M',                  'C',     'c'),
 ('G54', 'ɡ',  'L; NE; TINC',           'N',     'l'),
 ('G75', '9',  'R; N(UNT) with 2',      'N (L2); NTR (L3-L5)', 'r'),
 ('G6',  'ḞḞ', 'UND; UNDR; PERM; EM; ME; MER', 'UNDU', 'und'),
]

def latin_profile():
    txt = open(LAT, encoding='utf-8', errors='ignore').read().lower()
    words = re.findall(r'[a-z]+', txt)
    c = collections.defaultdict(collections.Counter)
    tot = 0
    for w in words:
        for i, ch in enumerate(w):
            pos = 'alone' if len(w) == 1 else 'first' if i == 0 else 'last' if i == len(w) - 1 else 'inside'
            c[ch][pos] += 1; tot += 1
    prof = {ch: (sum(k.values()), {p: k[p] / sum(k.values()) for p in ('first', 'last', 'inside', 'alone')})
            for ch, k in c.items()}
    return words, txt, prof, tot

def substring_share(txt, s):
    # share of letter positions covered by occurrences of s (letters only, lowercased)
    letters = ''.join(re.findall(r'[a-z]+', txt.lower()))
    return letters.count(s) * len(s) / len(letters)

def main():
    words, txt, prof, tot = latin_profile()
    pos = {r['code']: r for r in csv.DictReader(open(POS), delimiter='\t') if r['set'] == 'all'}
    sign_tot = sum(int(r['occurrences']) for r in pos.values())

    out = []
    for code, glyph, chart, used, latin_val in ROWS:
        r = pos[code]
        occ = int(r['occurrences'])
        row = dict(sign=code, feely_glyph=glyph, feely_chart_value=chart,
                   feely_label_value=used,
                   book_occurrences=occ, book_share=f'{occ/sign_tot:.1%}',
                   book_first=r['share_first'], book_last=r['share_last'],
                   book_inside=r['share_inside'], book_alone=r['share_alone'])
        lv = latin_val.lower()
        if ',' in lv:
            ls = lv.split(',')
            sumfreq = sum(prof[x][0] for x in ls if x in prof) / tot
            firsts = [prof[x][1]['first'] for x in ls if x in prof]
            lasts = [prof[x][1]['last'] for x in ls if x in prof]
            insides = [prof[x][1]['inside'] for x in ls if x in prof]
            row.update(latin_value='/'.join(x.upper() for x in ls),
                       latin_freq=f'{sumfreq:.1%} (sum of all four)',
                       latin_first=f'{min(firsts):.1%}-{max(firsts):.1%}',
                       latin_last=f'{min(lasts):.1%}-{max(lasts):.1%}',
                       latin_inside=f'{min(insides):.1%}-{max(insides):.1%}')
        elif len(lv) == 1 and lv in prof:
            n, p = prof[lv]
            row.update(latin_value=lv.upper(), latin_freq=f'{n/tot:.1%}',
                       latin_first=f"{p['first']:.1%}", latin_last=f"{p['last']:.1%}",
                       latin_inside=f"{p['inside']:.1%}")
        else:
            row.update(latin_value=lv.upper(), latin_freq=f'{substring_share(txt, lv):.2%} (as letters covered)',
                       latin_first='', latin_last='', latin_inside='')
        out.append(row)
    with open(os.path.join(HERE, 'positions_compare.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t')
        w.writeheader(); w.writerows(out)

    # Expansion frequencies: if a sign that makes up X% of all sign tokens
    # stood for a string s, s would cover X% of the text's letters.
    exp = []
    for s in ['und', 'undr', 'perm', 'em', 'me', 'mer', 'ntr', 'tinc', 'der', 'per', 'rum', 'hum', 'er', 're']:
        exp.append(dict(str=s, latin_share=f'{substring_share(txt, s):.2%}'))
    with open(os.path.join(HERE, 'expansion_frequency.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=['str', 'latin_share'], delimiter='\t')
        w.writeheader(); w.writerows(exp)

    print(f"{'sign':5} {'glyph':5} {'book%':6} {'first':6} {'last':6} {'inside':7} | {'Latin':5} {'freq':7} {'first':6} {'last':6} {'inside':7}")
    for r in out:
        print(f"{r['sign']:5} {r['feely_glyph']:5} {r['book_share']:6} {r['book_first']:6} {r['book_last']:6} {r['book_inside']:7} | "
              f"{r['latin_value']:5} {r['latin_freq']:7} {r['latin_first']:6} {r['latin_last']:6} {r['latin_inside']:7}")
    print('\nexpansion strings, share of Latin letters covered:')
    for e in exp: print(f"  {e['str']:5} {e['latin_share']}")

    # Word-final comparison: share of all words ending with each sign in the book
    # (positions.tsv runs = 34,453 comparable runs) and with each letter in Latin.
    runs = int(next(iter(pos.values()))['runs'])
    end_book = []
    for code, r in pos.items():
        n = int(r['occurrences']) * float(r['share_last'])
        end_book.append((n / runs, code, n))
    end_book.sort(reverse=True)
    latin_words = words
    lc = collections.Counter(w[-1] for w in latin_words)
    end_lat = sorted(((n / len(latin_words), ch) for ch, n in lc.items()), reverse=True)
    with open(os.path.join(HERE, 'endings_compare.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['lang', 'item', 'share_of_words'])
        for share, code, n in end_book:
            w.writerow(['book_sign', code, f'{share:.1%}'])
        for share, ch in end_lat:
            w.writerow(['latin_letter', ch, f'{share:.1%}'])
    print('\nbook signs ending most words (share of 34,453 comparable runs):')
    for share, code, n in end_book[:8]:
        print(f'  {code:4} {share:5.1%}')
    print('Latin letters ending most words (53,336 words):')
    for share, ch in end_lat[:8]:
        print(f'  {ch:4} {share:5.1%}')

if __name__ == '__main__':
    main()
