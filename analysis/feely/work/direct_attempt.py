#!/usr/bin/env python3
"""Direct attempts to read f78r with Feely's chart.

1. Literal chart key (one plain value per sign) - see mechanical_apply.py.
2. Every fixed key obtainable by choosing one printed chart value per sign.
3. Free choice per occurrence: can a word be turned into a Latin dictionary word
   by picking among the chart's alternatives?
4. The working key implied by Feely's own six labels.

Outputs: direct_attempt_summary.tsv, best_fixed_key.tsv,
free_choice_matches.tsv, working_key_decoded.tsv
"""
import csv, re, itertools, collections, os

ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual/symbols/words.tsv'
LAT = ROOT + '/analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt'
HERE = os.path.dirname(os.path.abspath(__file__))

# Chart alternatives for the ten sign groups confirmed on f78r's labels.
# Compound values that require a neighbouring 2 are omitted for standalone use.
ALLOWED = {
    '▲': ['F', 'O', 'B', 'V'],       # o
    '■': ['E'],                       # Ḟ
    '◆': ['CC', 'CM', 'MC', 'MM'],    # cc (two cups, each C or M)
    '●': ['C', 'M'],                  # c
    '★': ['I', 'EX', 'ME'],           # 8
    '□': ['L', 'NE', 'TINC'],         # ɡ
    '✚': ['R'],                       # 9 (chart's plain value)
    '✦': ['S'],                       # a
    '◈': ['A', 'T', 'ST', 'RUM'],     # 2
    '◤': ['UND', 'UNDR', 'PERM', 'EM', 'ME', 'MER'],  # ḞḞ
}
# Values Feely actually used in his six labels (majority/typical choice).
WORKING = {'▲':'F','■':'E','◆':'MM','●':'C','★':'I','□':'N','✚':'NTR',
           '✦':'S','◈':'T','◤':'UNDU'}

def symbols_of(s):
    out = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == '[':
            while i < len(s) and s[i] != ']':
                i += 1
            out.append('?')
        elif ch in '] .':
            pass
        elif ch in ALLOWED:
            out.append(ch)
        else:
            out.append('?')
        i += 1
    return out

def decode(s, key):
    out = []
    for ch in symbols_of(s):
        if ch in key:
            out.append(key[ch])
        else:
            out.append('?')
    return ''.join(out)

def main():
    rows = [r for r in csv.DictReader(open(VIS), delimiter='\t')
            if r['scan'] == '141' and int(r['segment']) < 900]
    byseg = collections.defaultdict(list)
    for r in rows:
        byseg[int(r['segment'])].append(r)
    prose = [r for r in rows if len(byseg[int(r['segment'])]) > 1]
    latin = set(re.findall('[a-z]+', open(LAT).read().lower()))
    covered = [r for r in prose if all(ch in ALLOWED for ch in symbols_of(r['symbols']))]

    # free choice per occurrence
    free = []
    for r in covered:
        lists = [ALLOWED[ch] for ch in symbols_of(r['symbols'])]
        matches = set()
        n = 1
        for l in lists:
            n *= len(l)
        if n <= 300000:
            for combo in itertools.product(*lists):
                s = ''.join(combo).lower()
                if s in latin:
                    matches.add(s.upper())
        if matches:
            free.append(dict(word=r['word'], symbols=r['symbols'],
                             matches=' '.join(sorted(matches))))
    with open(os.path.join(HERE, 'free_choice_matches.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=['word', 'symbols', 'matches'], delimiter='\t')
        w.writeheader(); w.writerows(free)

    # exhaustive search over fixed keys
    syms = sorted(ALLOWED)
    best_score = -1
    best = None
    for combo in itertools.product(*[ALLOWED[s] for s in syms]):
        key = dict(zip(syms, combo))
        hits = [r for r in covered if decode(r['symbols'], key).lower() in latin]
        if len(hits) > best_score:
            best_score = len(hits)
            best = (key, hits)
    key, hits = best
    with open(os.path.join(HERE, 'best_fixed_key.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['sign', 'best_value'])
        for s in syms:
            w.writerow([s, key[s]])
        w.writerow(['score', f'{len(hits)}/{len(covered)}'])
        w.writerow(['matches', ' '.join(sorted({decode(r['symbols'], key) for r in hits}))])

    # working key from Feely's labels
    wkey_hits = [r for r in covered if decode(r['symbols'], WORKING).lower() in latin]
    with open(os.path.join(HERE, 'working_key_decoded.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['segment', 'decoded_line'])
        for seg in sorted(byseg):
            ws = [r for r in byseg[seg] if len(byseg[seg]) > 1]
            if ws:
                w.writerow([f'{seg:03d}', ' '.join(decode(r['symbols'], WORKING) for r in ws)])

    summary = [
        dict(method='literal chart key (mechanical_apply.py)', tokens=len(covered),
             latin_hits=2, pct='1.4%', note='fixed plain values; EST, FECI'),
        dict(method='best fixed key from all chart alternatives', tokens=len(covered),
             latin_hits=len(hits), pct=f'{100*len(hits)/len(covered):.1f}%',
             note='assignment in best_fixed_key.tsv; repeated ISTINC/VER/A'),
        dict(method='free choice per occurrence', tokens=len(covered),
             latin_hits=len(free), pct=f'{100*len(free)/len(covered):.1f}%',
             note='each word independently allowed to pick a Latin match'),
        dict(method='working key from Feely labels', tokens=len(covered),
             latin_hits=len(wkey_hits), pct=f'{100*len(wkey_hits)/len(covered):.1f}%',
             note='▲F ■E ◆MM ●C ★I □N ✚NTR ✦S ◈T ◤UNDU'),
    ]
    with open(os.path.join(HERE, 'direct_attempt_summary.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]), delimiter='\t')
        w.writeheader(); w.writerows(summary)
    for r in summary:
        print(r)
    print('\nbest fixed key:', {s: key[s] for s in syms})
    print('best fixed hits:', sorted({decode(r['symbols'], key) for r in hits}))
    print('free-choice matches:', [f['matches'] for f in free])

if __name__ == '__main__':
    main()
